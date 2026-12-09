---
title: 'claude-code-agents: Claude Code Subagent Configuration - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Claude Code
published: '2026-08-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/claude-code-agents.yaml
biupoc_url: https://poc.biu.life/ti/TLnDBz6uyhyiZLWPaFPjre5Fog-OeybbZJNPoo083rYsdMuMfFKfrDZrrZF3jHZ44scdTZuGkJNXMKlIk7m1x1imAWPzEJgkT2wyzD1RNw
references:
- https://code.claude.com/docs/en/sub-agents.md
- https://code.claude.com/docs/en/subagents
- https://claude.com/blog/subagents-in-claude-code
- https://catalog.lintel.tools/schemas/claude-code/agent/
- https://code.claude.com/docs/en/agent-sdk/subagents.md
- https://fast.io/resources/claude-code-subagents-guide/
- https://computingforgeeks.com/claude-code-subagents-guide/
- https://www.builder.io/blog/claude-code-subagents
- https://hackernoon.com/navigating-claude-code-subagents-done-right
- https://www.xda-developers.com/ignored-claude-codes-subagents-until-i-realized-what-i-was-missing/
- https://claudify.tech/blog/claude-code-custom-subagents
- https://www.vibecodingacademy.ai/blog/claude-code-subagents-complete-guide
- https://ssojet.com/blog/coding-subagent-configs
- https://code.claude.com/docs/zh-TW/sub-agents
---

# claude-code-agents: Claude Code Subagent Configuration - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TLnDBz6uyhyiZLWPaFPjre5Fog-OeybbZJNPoo083rYsdMuMfFKfrDZrrZF3jHZ44scdTZuGkJNXMKlIk7m1x1imAWPzEJgkT2wyzD1RNw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Claude Code
- **收录日期**：2026-08-16
- **PoC 状态**：Public

## 描述

Claude Code subagent configuration files under `.claude/agents/` were detected on the web server. Each `.md` file in this directory defines a specialized AI subagent (name, description, tool allow-list, system prompt) that Claude Code will delegate work to. Exposure of these files can leak custom system prompts (often containing internal API endpoints, business logic, prompt-engineering secrets), tool permission grants, and information about the project's internal automation setup. Directory listings on `.claude/agents/` further expose the full inventory of subagents defined for a project.

## PoC

```yaml
id: claude-code-agents

info:
  name: Claude Code Subagent Configuration - Exposure
  author: shadowhunter-92
  severity: low
  description: |
    Claude Code subagent configuration files under `.claude/agents/` were detected on the web server. Each `.md` file in this directory defines a specialized AI subagent (name, description, tool allow-list, system prompt) that Claude Code will delegate work to. Exposure of these files can leak custom system prompts (often containing internal API endpoints, business logic, prompt-engineering secrets), tool permission grants, and information about the project's internal automation setup. Directory listings on `.claude/agents/` further expose the full inventory of subagents defined for a project.
  reference:
    - https://docs.claude.com/en/docs/claude-code/sub-agents
    - https://docs.claude.com/en/docs/claude-code/settings
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200,CWE-538
  metadata:
    verified: true
    max-request: 4
    shodan-query: http.html:"claude"
  tags: config,exposure,claude,claude-code,anthropic,ai,subagent

http:
  - method: GET
    path:
      - "{{BaseURL}}/.claude/agents/"
      - "{{BaseURL}}/.claude/agents/index.md"
      - "{{BaseURL}}/.claude/agents/README.md"
      - "{{BaseURL}}/.claude/agents/code-reviewer.md"

    stop-at-first-match: false

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        condition: or
        regex:
          - '(?s)^---\s*\n.*?\bname:\s*[A-Za-z0-9_-]+.*?\bdescription:\s*.*?\n---'
          - '(?i)Index of /\.claude/agents'
          - '(?i)Directory listing for /\.claude/agents'
          - '>[a-zA-Z0-9_.-]+\.md<'

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        name: agent_name
        part: body
        regex:
          - 'name:\s*["'']?([a-zA-Z0-9_-]+)'

      - type: regex
        name: allowed_tools
        part: body
        regex:
          - 'tools:\s*\[?([^\]\n]+)'

      - type: regex
        name: agent_files
        part: body
        regex:
          - '>([a-zA-Z0-9_.-]+\.md)<'
# digest: 4b0a004830460221009c30dee88c60b9fc9b3842b458fddfba07c4fbf62774566705f45b670ad16b2c02210092ad4c093ba3dbc10e631a77118faa398c57e0a5f684bca46a7b6d79a3277810:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_claude-code-agents-claude-code-subagent-configuration-exposure.yaml`](../../pocs/2026/2026_claude-code-agents-claude-code-subagent-configuration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/claude-code-agents.yaml
- https://code.claude.com/docs/en/sub-agents.md
- https://code.claude.com/docs/en/subagents
- https://claude.com/blog/subagents-in-claude-code
- https://catalog.lintel.tools/schemas/claude-code/agent/
- https://code.claude.com/docs/en/agent-sdk/subagents.md
- https://fast.io/resources/claude-code-subagents-guide/
- https://computingforgeeks.com/claude-code-subagents-guide/
- https://www.builder.io/blog/claude-code-subagents
- https://hackernoon.com/navigating-claude-code-subagents-done-right
- https://www.xda-developers.com/ignored-claude-codes-subagents-until-i-realized-what-i-was-missing/
- https://claudify.tech/blog/claude-code-custom-subagents
- https://www.vibecodingacademy.ai/blog/claude-code-subagents-complete-guide
- https://ssojet.com/blog/coding-subagent-configs
- https://code.claude.com/docs/zh-TW/sub-agents
