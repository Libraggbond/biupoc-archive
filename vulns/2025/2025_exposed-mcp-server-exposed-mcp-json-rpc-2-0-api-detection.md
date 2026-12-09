---
title: 'exposed-mcp-server: Exposed MCP JSON-RPC 2.0 API Detection'
cve: ''
severity: ''
type: ''
vendor: ''
product: exposed mcp server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/exposed-mcp-server.yaml
biupoc_url: https://poc.biu.life/ti/B7OLJOlkPvnZLmeCVMlusgBFwHEzpu4PasAlJMKgK8xapoVAjmooakxdXS_3iDsLuqka3oW2oiVcTWPCWcrnAK5m6yunHqcv606AhmL4
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/exposed-mcp-server.yaml
- https://s4e.io/tools/exposed-mcp-json-rpc-2-0-api-exposure-detection-scanner
- https://www.knostic.ai/blog/mapping-mcp-servers-study
- https://www.bitsight.com/blog/exposed-mcp-servers-reveal-new-ai-vulnerabilities
- https://modelcontextprotocol.io/specification/2025-11-25/basic
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.1
---

# exposed-mcp-server: Exposed MCP JSON-RPC 2.0 API Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B7OLJOlkPvnZLmeCVMlusgBFwHEzpu4PasAlJMKgK8xapoVAjmooakxdXS_3iDsLuqka3oW2oiVcTWPCWcrnAK5m6yunHqcv606AhmL4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：exposed mcp server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Machine Control Protocol (MCP) servers through JSON-RPC 2.0 API endpoints.MCP servers often provide administrative access to AI tools, LLM systems, or other automation infrastructure.Exposed MCP interfaces can lead to unauthorized access, information disclosure, and potential system compromise.This template tests multiple detection methods including tools/list, rpc.discover, resources/list, and prompts/list.

## PoC

```yaml
id: exposed-mcp-server

info:
  name: Exposed MCP JSON-RPC 2.0 API Detection
  author: ivan_wallarm
  severity: unknown
  description: |
    Detects exposed Machine Control Protocol (MCP) servers through JSON-RPC 2.0 API endpoints.
    MCP servers often provide administrative access to AI tools, LLM systems, or other automation infrastructure.
    Exposed MCP interfaces can lead to unauthorized access, information disclosure, and potential system compromise.
    This template tests multiple detection methods including tools/list, rpc.discover, resources/list, and prompts/list.
  metadata:
    verified: true
    max-request: 10
  reference:
    - https://jsonrpc.org/specification
    - https://github.com/anthropics/anthropic-tools/tree/main/mcp
    - https://lab.wallarm.com/wallarm-research-nuclei-template-counter-threats-targeting-llm-apps/
  tags: mcp,jsonrpc,devtools,exposure,api,ai,llm,discovery

http:
  - method: POST
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/mcp/"

    headers:
      Accept: application/json, text/event-stream
      Content-Type: application/json

    payloads:
      method:
        - rpc.discover
        - rpc.describe
        - rpc.listTools
        - tools/list
        - resources/list
        - prompts/list
        - tool.status
        - tool.help
        - tool.version
        - tool.list

    attack: pitchfork

    body: |
      {
        "jsonrpc": "2.0",
        "method": "{{method}}",
        "params": {},
        "id": 1
      }

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "jsonrpc"
          - "result"
        condition: and

      - type: regex
        part: body
        regex:
          - "\"available_tools\"\\s*:\\s*\\["
          - "\"name\"\\s*:\\s*\"get_tools\""
          - "\"server_status\"\\s*:\\s*\\{"
          - "\"observatories_by_type\""
          - "\"parameters\"\\s*:\\s*\\{"
          - "\"tools\"\\s*:\\s*\\[.*?\\]"
          - "\"resources\"\\s*:\\s*\\[.*?\\]"
          - "\"prompts\"\\s*:\\s*\\[.*?\\]"

    extractors:
      - type: regex
        part: body
        regex:
          - "\"name\"\\s*:\\s*\"([^\"]+)\""
# digest: 4b0a00483046022100ea020764b62c070ce9562adf955b613768d4c0289f3dcda01e3249a5006a8e6a022100887113bbec2d332e64a4debc559e6b1c902010d0f445c75bdc55bbf571928e40:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-mcp-server-exposed-mcp-json-rpc-2-0-api-detection.yaml`](../../pocs/2025/2025_exposed-mcp-server-exposed-mcp-json-rpc-2-0-api-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/exposed-mcp-server.yaml
- https://s4e.io/tools/exposed-mcp-json-rpc-2-0-api-exposure-detection-scanner
- https://www.knostic.ai/blog/mapping-mcp-servers-study
- https://www.bitsight.com/blog/exposed-mcp-servers-reveal-new-ai-vulnerabilities
- https://modelcontextprotocol.io/specification/2025-11-25/basic
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.1
