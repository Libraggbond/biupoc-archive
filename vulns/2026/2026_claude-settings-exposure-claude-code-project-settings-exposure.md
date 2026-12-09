---
title: 'claude-settings-exposure: Claude Code Project Settings Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Claude Code
published: '2026-08-03'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/claude-settings-exposure.yaml
biupoc_url: https://poc.biu.life/ti/6vCWBetEXh1PXk8EzaGiHqcIEs8ZS_xfGb1_YDTr2DUpXTHli8QWwNHA1W-O9FyjTum-ORY5GFvCZXkgsu3lY9HI36e2MgsE
references:
- https://docs.claude.com/en/docs/claude-code/settings.md
- https://code.claude.com/docs/en/auto-mode-config
- https://www.strongly.ai/blog/stop-leaking-secrets-claude-code.html
- https://cc.bruniaux.com/guide/data-privacy/
- https://github.com/anthropics/claude-code/issues/81278
- https://dev.classmethod.jp/articles/claude-code-settings-security-risk/
- https://www.mintlify.com/best-practices/settings
- https://scalably.io/blog/claude-code-settings-json
- https://docs.anthropic.com/en/docs/claude-code/settings
- https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-settings.md
- https://raw.githubusercontent.com/anthropics/claude-code/main/examples/settings/README.md
- https://www.xda-developers.com/claude-code-settings-always-change-depending-on-the-project/
- https://github.com/nikvdp/cco
- https://www.infoq.com/news/2025/11/anthropic-claude-code-sandbox/
- https://www.token.security/blog/how-to-stop-exposing-secrets-on-your-mcp-configs
---

# claude-settings-exposure: Claude Code Project Settings Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6vCWBetEXh1PXk8EzaGiHqcIEs8ZS_xfGb1_YDTr2DUpXTHli8QWwNHA1W-O9FyjTum-ORY5GFvCZXkgsu3lY9HI36e2MgsE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Claude Code
- **收录日期**：2026-08-03
- **PoC 状态**：Public

## 描述

Claude Code project configuration file (.claude/settings.json or .claude/settings.local.json) was detected on the web server. This file controls Claude Code's runtime behavior including permission rules (Bash allow/deny lists, file access), environment variables, hooks that execute shell commands on lifecycle events, and MCP server configurations. Exposure of this file may leak sensitive permission rules, environment variables (including API keys placed in the env block), and reveal information about the project's internal automation setup.

## PoC

```yaml
id: claude-settings-exposure

info:
  name: Claude Code Project Settings Exposure
  author: shadowhunter-92
  severity: medium
  description: |
    Claude Code project configuration file (.claude/settings.json or .claude/settings.local.json) was detected on the web server. This file controls Claude Code's runtime behavior including permission rules (Bash allow/deny lists, file access), environment variables, hooks that execute shell commands on lifecycle events, and MCP server configurations. Exposure of this file may leak sensitive permission rules, environment variables (including API keys placed in the env block), and reveal information about the project's internal automation setup.
  reference:
    - https://docs.claude.com/en/docs/claude-code/settings
    - https://docs.claude.com/en/docs/claude-code/permissions
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200,CWE-538
  metadata:
    verified: true
    max-request: 3
    shodan-query: http.html:"claude"
  tags: config,exposure,claude,claude-code,anthropic,ai

http:
  - method: GET
    path:
      - "{{BaseURL}}/.claude/settings.json"
      - "{{BaseURL}}/.claude/settings.local.json"
      - "{{BaseURL}}/.mcp.json"

    stop-at-first-match: false

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'contains_any(body, "\"permissions\"", "\"hooks\"", "\"env\"", "\"mcpServers\"", "\"additionalDirectories\"", "\"enableAllProjectMcpServers\"", "\"defaultMode\"")'

      - type: word
        part: content_type
        words:
          - "application/json"
          - "text/json"
          - "text/plain"
          - "application/octet-stream"
        condition: or

      - type: status
        status:
          - 200
# digest: 490a0046304402207a101efa867afc4b6ec17c383a0ee147a44fb5ad6c6245ad57220778ffa16bdc02203fe1850a99d82e71d979359a049940af6245cec054566655b67ec39fc8730547:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_claude-settings-exposure-claude-code-project-settings-exposure.yaml`](../../pocs/2026/2026_claude-settings-exposure-claude-code-project-settings-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/claude-settings-exposure.yaml
- https://docs.claude.com/en/docs/claude-code/settings.md
- https://code.claude.com/docs/en/auto-mode-config
- https://www.strongly.ai/blog/stop-leaking-secrets-claude-code.html
- https://cc.bruniaux.com/guide/data-privacy/
- https://github.com/anthropics/claude-code/issues/81278
- https://dev.classmethod.jp/articles/claude-code-settings-security-risk/
- https://www.mintlify.com/best-practices/settings
- https://scalably.io/blog/claude-code-settings-json
- https://docs.anthropic.com/en/docs/claude-code/settings
- https://github.com/shanraisshan/claude-code-best-practice/blob/main/reports/claude-settings.md
- https://raw.githubusercontent.com/anthropics/claude-code/main/examples/settings/README.md
- https://www.xda-developers.com/claude-code-settings-always-change-depending-on-the-project/
- https://github.com/nikvdp/cco
- https://www.infoq.com/news/2025/11/anthropic-claude-code-sandbox/
- https://www.token.security/blog/how-to-stop-exposing-secrets-on-your-mcp-configs
