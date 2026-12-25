# GitHub MCP Setup / Operation: <repository>

**Date:** <YYYY-MM-DD> · **README checked:** <date> · **Status:** planned / connected / operation done

## 1. Request
- Repository · owner · branch · operation · read or write

## 2. Connection
- Server: remote (`https://api.githubcopilot.com/mcp/`) / local Docker / local binary
- Auth: OAuth / fine-grained PAT (repos: <...>, permissions: <...>, expiry: <...>), stored in <host config / secret store>
- Mode: read-only yes/no · toolsets: <...>
- Tools actually exposed: <list from the server>

## 3. Baseline (read-only)
- Default branch · latest commit SHA · relevant files

## 4. Proposed change (needs approval)
- Branch · files · diff summary · PR title and description

## 5. Result (read back)
- Commit SHA · PR number and URL · checks status
