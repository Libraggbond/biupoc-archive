---
title: 'mcp-streamable-http-exposure: MCP Streamable HTTP Server - Unauthenticated Initialize'
cve: ''
severity: ''
type: ''
vendor: ''
product: ''
published: '2026-09-28'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/mcp-streamable-http-exposure.yaml
biupoc_url: https://poc.biu.life/ti/aGeStX70RkQO_UGtTulp1o6isefIWLcSoBhhiydCbk6Z8RAB0z6r-ignvZuw8NSkqI9TJwaOfb-3YPq4CIOTPeNTQA6xObVrUjo6LFOBMF1826tqkm6IB5MOHu1oiMMLu6e9Fg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/mcp-streamable-http-exposure.yaml
---

# mcp-streamable-http-exposure: MCP Streamable HTTP Server - Unauthenticated Initialize

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aGeStX70RkQO_UGtTulp1o6isefIWLcSoBhhiydCbk6Z8RAB0z6r-ignvZuw8NSkqI9TJwaOfb-3YPq4CIOTPeNTQA6xObVrUjo6LFOBMF1826tqkm6IB5MOHu1oiMMLu6e9Fg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **收录日期**：2026-09-28
- **PoC 状态**：Public

## 描述

Detects a Model Context Protocol server exposing the Streamable HTTP transport that completes the JSON-RPC 2.0 `initialize` handshake without any credentials. The MCP lifecycle requires `initialize` to be the first interaction on a connection, and a spec-compliant server answers it with an InitializeResult carrying `protocolVersion`, `capabilities` and `serverInfo`. Receiving that result from an unauthenticated POST shows the endpoint performs no authorization before entering the operation phase, so any caller can go on to enumerate and invoke the tools, resources and prompts the server exposes.

## PoC

```yaml
id: mcp-streamable-http-exposure

info:
  name: MCP Streamable HTTP Server - Unauthenticated Initialize
  author: DevamShah
  severity: unknown
  description: |
    Detects a Model Context Protocol server exposing the Streamable HTTP transport that completes the JSON-RPC 2.0 `initialize` handshake without any credentials. The MCP lifecycle requires `initialize` to be the first interaction on a connection, and a spec-compliant server answers it with an InitializeResult carrying `protocolVersion`, `capabilities` and `serverInfo`. Receiving that result from an unauthenticated POST shows the endpoint performs no authorization before entering the operation phase, so any caller can go on to enumerate and invoke the tools, resources and prompts the server exposes.
  impact: |
    An unauthenticated client can negotiate a session and then reach every capability advertised in the handshake, which commonly includes filesystem access, database queries, cloud API calls and shell execution depending on what the operator wired into the server.
  remediation: |
    Require authentication on the MCP endpoint, validate the Origin header to prevent DNS rebinding, and bind local servers to 127.0.0.1 instead of 0.0.0.0.
  reference:
    - https://modelcontextprotocol.io/specification/2025-06-18/basic/transports
    - https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle
  metadata:
    verified: true
    max-request: 4
    fofa-query: header="mcp-session-id"
  tags: mcp,jsonrpc,exposure,api,ai,llm,unauth

http:
  - method: POST
    path:
      - "{{BaseURL}}{{path}}"

    headers:
      Content-Type: application/json
      Accept: application/json, text/event-stream

    body: |
      {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"nuclei","version":"1.0"}}}

    payloads:
      path:
        - "/"
        - "/mcp"
        - "/mcp/"
        - "/api/mcp"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - '"protocolVersion"\s*:\s*"\d{4}-\d{2}-\d{2}"'

      - type: dsl
        dsl:
          - 'contains_all(body, "serverInfo", "capabilities", "jsonrpc")'
          - 'contains(content_type, "application/json") || contains(content_type, "text/event-stream")'
          - 'status_code == 200'
        condition: and

    extractors:
      - type: regex
        name: protocol_version
        part: body
        group: 1
        regex:
          - '"protocolVersion"\s*:\s*"(\d{4}-\d{2}-\d{2})"'

      - type: regex
        name: server
        part: body
        group: 1
        regex:
          - '"serverInfo"\s*:\s*\{[^}]*?"name"\s*:\s*"([^"]+)"'
# digest: 4a0a00473045022026a38c8c7f1007b8523ca08081d33982abce837392b10517b63c00e4e7101625022100abf1b05ae6a1fd3407d5591ccc7efda9e1724cda8c9a70a1c86d2d1167287242:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_mcp-streamable-http-exposure-mcp-streamable-http-server-unauthenticated-initialize.yaml`](../../pocs/2026/2026_mcp-streamable-http-exposure-mcp-streamable-http-server-unauthenticated-initialize.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/mcp-streamable-http-exposure.yaml
