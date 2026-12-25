import argparse,json,html,io
from pathlib import Path

def main():
    p=argparse.ArgumentParser(); p.add_argument('input',type=Path); p.add_argument('output',type=Path); p.add_argument('--font',type=Path,default=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')); a=p.parse_args()
    if a.input.stat().st_size>2000000: p.error('input too large')
    d=json.loads(a.input.read_text(encoding='utf-8'))
    if not isinstance(d,dict) or not isinstance(d.get('title'),str) or not isinstance(d.get('sections'),list): p.error('invalid document')
    if any(not isinstance(s,dict) or not isinstance(s.get('heading'),str) or not isinstance(s.get('text'),str) for s in d['sections']): p.error('invalid section')
    suffix=a.output.suffix.lower(); buf=io.BytesIO()
    if suffix=='.html':
        e=html.escape; body=''.join('<section><h2>'+e(s['heading'])+'</h2><p>'+e(s['text']).replace('\n','<br>')+'</p></section>' for s in d['sections']); buf.write(('<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src &apos;none&apos;"><title>'+e(d['title'])+'</title><h1>'+e(d['title'])+'</h1>'+body+'</html>').encode())
    elif suffix=='.docx':
        from docx import Document
        doc=Document(); doc.add_heading(d['title'],0)
        for s in d['sections']: doc.add_heading(s['heading'],1); doc.add_paragraph(s['text'])
        doc.save(buf)
    elif suffix=='.pdf':
        from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        if not a.font.is_file(): p.error('provide an installed Unicode TrueType font with --font')
        font=TTFont('LessonUnicode',str(a.font)); pdfmetrics.registerFont(font)
        chars=''.join([d['title']]+[s[k] for s in d['sections'] for k in ('heading','text')])
        if any(ord(c) not in font.face.charToGlyph for c in chars if not c.isspace()): p.error('font lacks required glyphs')
        styles=getSampleStyleSheet()
        for style in styles.byName.values(): style.fontName='LessonUnicode'
        story=[Paragraph(html.escape(d['title']),styles['Title'])]
        for s in d['sections']: story.extend([Paragraph(html.escape(s['heading']),styles['Heading2']),Paragraph(html.escape(s['text']).replace('\n','<br/>'),styles['BodyText']),Spacer(1,8)])
        SimpleDocTemplate(buf,pagesize=A4).build(story)
    else: p.error('choose .html, .docx or .pdf')
    with a.output.open('xb') as f:f.write(buf.getvalue())
if __name__=='__main__': main()
