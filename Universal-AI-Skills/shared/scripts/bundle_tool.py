import argparse, json, re, html, hashlib, base64, shutil, tempfile
from pathlib import Path
from urllib.parse import unquote, urlsplit
import yaml

class StrictLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        result={}
        for k,v in node.value:
            key=self.construct_object(k,deep=deep)
            if key in result: raise ValueError('duplicate key '+repr(key)[:40])
            if not isinstance(key,(str,int,float,bool)) and key is not None: raise UnsafeYAML('complex mapping key')
            result[key]=self.construct_object(v,deep=deep)
        return result

class UnsafeYAML(ValueError):
    """Not a spec violation: this tool refuses to read the file for safety."""

def frontmatter(text):
    """Return (mapping or None, body). None means the file has no frontmatter block. Raises ValueError if a block exists but is not a valid YAML mapping."""
    text=text.replace('\r\n','\n')
    if not text.startswith('---\n'): return None,text
    match=re.match(r'\A---\n(?:(.*?)\n)?---(?:\n|$)',text,re.S)
    if not match: raise ValueError('frontmatter has no closing --- line')
    raw=match.group(1) or ''; body='\n'+text[match.end():]
    if len(raw)>65536: raise UnsafeYAML('frontmatter over 64 KiB')
    for token in yaml.scan(raw):
        if isinstance(token,(yaml.tokens.AliasToken,yaml.tokens.AnchorToken,yaml.tokens.TagToken)): raise UnsafeYAML('frontmatter uses YAML anchors, aliases or tags')
    data=yaml.load(raw,Loader=StrictLoader) if raw.strip() else {}
    if not isinstance(data,dict): raise ValueError('frontmatter is not a YAML mapping')
    return data,body

def metadata(text):
    data,body=frontmatter(text)
    if data is None: raise ValueError('missing frontmatter')
    if not isinstance(data.get('type'),str) or not data['type'].strip(): raise ValueError('missing type')
    return data,body

import datetime
STATUS={'draft','stable','deprecated'}
def valid_date(s):
    try: datetime.date.fromisoformat(s); return True
    except ValueError: return False
ISO_DATE=re.compile(r'\d{4}-\d{2}-\d{2}')

def check_concept(key,data,warnings):
    # OKF 0.3 §5: shapes that consumers ignore or treat specially. Warnings only; the bundle stays conformant (§11.2).
    src=data.get('sources')
    if src not in (None,'',[]):
        for i,e in enumerate(src if isinstance(src,list) else [src]):
            if not isinstance(e,dict) or not e.get('resource'): warnings.append(f'{key}: sources entry {i+1} has no resource key (ignored by consumers, §5.1)')
    st=data.get('status')
    if st not in (None,'',[]) and not (isinstance(st,str) and st in STATUS): warnings.append(f'{key}: status {st!r} is not draft/stable/deprecated (consumers treat it as not current, §5.4)')
    if data.get('superseded_by') and st!='deprecated': warnings.append(f'{key}: superseded_by without status: deprecated has no meaning (§5.4)')

def check_reserved(key,text,errors,warnings):
    # OKF 0.3 §8 (index.md) and §9 (log.md). A reserved file that breaks these rules makes the bundle non-conformant (§11.1).
    name=key.rsplit('/',1)[-1]
    try: data,body=frontmatter(text)
    except UnsafeYAML as e: warnings.append(key+': not read, tool safety limit (not a spec rule): '+str(e)); return None
    except (ValueError, yaml.YAMLError, RecursionError) as e: errors.append(key+': invalid frontmatter: '+' '.join(str(e).split())[:160]); return None
    if name=='index.md':
        if data is not None and key!='index.md': errors.append(key+': index.md below the bundle root must not have frontmatter (§8)')
        if key=='index.md':
            if data is None or not data.get('okf_version'): warnings.append('index.md: no okf_version in root index frontmatter (SHOULD, §8.1)')
            else:
                if not isinstance(data['okf_version'],str): warnings.append('index.md: okf_version should be a quoted string, e.g. "0.3" (§8.1)')
                return str(data['okf_version'])
        return None
    if data is not None: errors.append(key+': log.md must not have frontmatter (§9)')
    dates=[]
    plain=re.sub(r'^(```|~~~).*?^\1[^\n]*$','',body,flags=re.S|re.M)
    for h in re.findall(r'^##\s+(.+?)\s*$',plain,re.M):
        if ISO_DATE.fullmatch(h) and valid_date(h): dates.append(h)
        else: errors.append(key+': log date heading is not YYYY-MM-DD (MUST, §9): '+h[:40])
    if dates!=sorted(dates,reverse=True): warnings.append(key+': log dates are not newest first (§9)')
    return None

def inspect(root):
    root=root.resolve(); nodes={}; errors=[]; warnings=[]; edges=[]; version=None; concepts=set()
    for p in sorted(root.rglob('*')):
        rel=p.relative_to(root)
        if any(part.startswith('.') for part in rel.parts): continue  # §3.2: dot-paths are not part of the bundle
        if p.is_symlink(): warnings.append(rel.as_posix()+': symlink skipped (not followed)'); continue
        if not p.is_file() or p.suffix!='.md': continue
        key=rel.as_posix()
        try:
            if p.stat().st_size>2000000: raise ValueError('file too large to read')
            text=p.read_text(encoding='utf-8')
        except (ValueError, OSError, UnicodeDecodeError) as e: errors.append(key+': '+str(e)); continue
        nodes[key]=text
        if p.name in ('index.md','log.md'):
            v=check_reserved(key,text,errors,warnings)
            if v is not None: version=v
            continue
        try: data,_=frontmatter(text)
        except UnsafeYAML as e: warnings.append(key+': not read, tool safety limit (not a spec rule): '+str(e)); continue
        except (ValueError, yaml.YAMLError, RecursionError) as e: errors.append(key+': invalid frontmatter: '+' '.join(str(e).split())[:160]+' (§4)'); continue
        if data is None or not isinstance(data.get('type'),str) or not data['type'].strip():
            warnings.append(key+': no frontmatter type, so not a concept; consumers skip it (§3.2)'); continue
        concepts.add(key); check_concept(key,data,warnings)
    if 'index.md' not in nodes: warnings.append('no root index.md (optional; SHOULD exist with okf_version, §8.1)')
    for key,text in nodes.items():
        text=re.sub(r'^(```|~~~).*?^\1[^\n]*$','',text,flags=re.S|re.M); text=re.sub(r'`[^`\n]*`','',text)
        for link in re.findall(r'\]\(([^)\s]+)(?:\s+"[^"]*")?\)',text):
            try:
                u=urlsplit(link)
                if u.scheme or u.netloc or not u.path: continue
                path=unquote(u.path)
                # OKF 0.3 §6: '/' resolves from the bundle root, anything else from the linking file's folder. Both forms are valid.
                target=(root/path.lstrip('/')).resolve() if path.startswith('/') else (root/Path(key).parent/path).resolve()
                if not target.is_relative_to(root): warnings.append(key+': link points outside the bundle ('+link+'); treated as external, not read (§6)'); continue
                dest=target.relative_to(root).as_posix()
                if target.is_dir(): continue
                edges.append((key,dest))
                if not target.exists(): warnings.append(key+': broken link '+dest+' (allowed; consumers must accept broken links, §6.1)')
            except ValueError: warnings.append(key+': unreadable link target '+link[:60])
    return nodes,edges,errors,warnings,version

def render(nodes,edges):
    # Data enters HTML only through escaped attributes and text; script is constant.
    script="""const q=document.querySelector('#query'); const rows=[...document.querySelectorAll('li[data-name]')]; q.addEventListener('input',()=>{for(const r of rows)r.hidden=!r.dataset.name.toLowerCase().includes(q.value.toLowerCase())}); for(const b of document.querySelectorAll('button[data-node]'))b.addEventListener('click',()=>{const n=b.dataset.node;for(const e of document.querySelectorAll('line'))e.setAttribute('stroke',e.dataset.a===n||e.dataset.b===n?'red':'gray');document.querySelector('#selected').textContent=n;});"""
    digest=base64.b64encode(hashlib.sha256(script.encode()).digest()).decode(); esc=lambda x:html.escape(x,quote=True)
    names=list(nodes); pos={n:(80+(i%5)*150,60+(i//5)*80) for i,n in enumerate(names)}
    lines=''.join(f'<line x1="{pos[a][0]}" y1="{pos[a][1]}" x2="{pos[b][0]}" y2="{pos[b][1]}" stroke="gray" data-a="{esc(a)}" data-b="{esc(b)}"/>' for a,b in edges if a in pos and b in pos)
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="10" fill="navy"><title>{esc(n)}</title></circle><text x="{x}" y="{y+25}" text-anchor="middle" font-size="10">{esc(n[:22])}</text>' for n,(x,y) in pos.items())
    rows=''.join(f'<li data-name="{esc(n)}"><button data-node="{esc(n)}">{esc(n)}</button><ul>'+''.join('<li>'+esc(b)+'</li>' for a,b in edges if a==n)+'</ul></li>' for n in names)
    return f'<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'sha256-{digest}\'; base-uri \'none\'; form-action \'none\'"><title>Knowledge graph</title><h1>Knowledge graph</h1><label>Filter concepts <input id="query"></label><p id="selected" aria-live="polite"></p><svg role="img" aria-label="Concept relationships" viewBox="0 0 800 {max(120,100+80*((len(names)+4)//5))}" width="800">{lines}{dots}</svg><ul>{rows}</ul><script>{script}</script></html>'

def main():
    p=argparse.ArgumentParser(description='OKF 0.3 bundle checker and graph renderer. errors = the bundle is not conformant (§11.1: frontmatter that is not a YAML mapping, index.md/log.md rules); warnings = allowed but worth fixing. For a formal conformance claim also run the OKF reference validator.'); p.add_argument('mode',choices=['check','render','migrate']); p.add_argument('root',type=Path); p.add_argument('--output',type=Path); p.add_argument('--strict',action='store_true',help='treat warnings as failures'); a=p.parse_args()
    if not a.root.is_dir(): p.error('root must be a directory')
    nodes,edges,errors,warnings,version=inspect(a.root)
    if a.mode!='check':
        if not a.output or a.output.exists(): p.error('new --output required')
        if errors: print(json.dumps({'errors':errors,'warnings':warnings})); return 1
        if a.mode=='render':
            with a.output.open('x',encoding='utf-8') as f:f.write(render(nodes,edges))
        else:
            # Local profile v1 -> v2: preserve original fields and bodies; no in-place changes.
            if a.output.resolve().is_relative_to(a.root.resolve()): p.error('destination must be outside source')
            a.output.mkdir()
            try:
                for asset in a.root.rglob('*'):
                    rel=asset.relative_to(a.root)
                    if asset.is_symlink() or any(x.startswith('.') for x in rel.parts): continue
                    if asset.is_file() and asset.suffix!='.md':
                        dest=a.output/asset.relative_to(a.root); dest.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(asset,dest)
                for key,text in nodes.items():
                    dest=a.output/key; dest.parent.mkdir(parents=True,exist_ok=True)
                    meta,body=frontmatter(text) if dest.name not in ('index.md','log.md') else (None,text)
                    if meta is not None and isinstance(meta.get('type'),str) and meta['type'].strip():
                        if meta.get('profile_version',1)!=1: raise ValueError('unsupported source profile')
                        meta['profile_version']=2; text='---\n'+yaml.safe_dump(meta,sort_keys=False,allow_unicode=True)+'---'+body
                    dest.write_text(text,encoding='utf-8')
                if inspect(a.output)[2]: raise ValueError('migration validation failed')
            except Exception: shutil.rmtree(a.output); raise
    print(json.dumps({'okf_version':version,'nodes':len(nodes),'edges':len(edges),'errors':errors,'warnings':warnings}))
    return int(bool(errors) or (a.strict and bool(warnings)))
if __name__=='__main__': raise SystemExit(main())
