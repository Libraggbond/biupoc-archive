---
title: 'exposed-mcp-sse-server: MCP SSE API Exposed - Detect'
cve: ''
severity: ''
type: ''
vendor: ''
product: exposed mcp sse server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/exposed-mcp-sse-server.yaml
biupoc_url: https://poc.biu.life/ti/Oc1xLHgnO0ROii3j5j-H2Q-iw2twj8jAxoKJ_XikW2aPsjIH7Xn3k5ItsotpYktscdMZvjGKALiEZ_hOWM-hYssxn-klqd1R
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/exposed-mcp-sse-server.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://github.com/projectdiscovery/nuclei-templates/issues/12269
- https://medium.com/@domwhewell/exploring-model-context-protocol-mcp-bca7175347fd
- https://www.bitsight.com/blog/exposed-mcp-servers-reveal-new-ai-vulnerabilities
- https://www.knostic.ai/blog/find-mcp-server-shodan
- https://cve.imfht.com/poc_detail/bed385bf348a2b53326af0283b194411012f0fd8
---

# exposed-mcp-sse-server: MCP SSE API Exposed - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Oc1xLHgnO0ROii3j5j-H2Q-iw2twj8jAxoKJ_XikW2aPsjIH7Xn3k5ItsotpYktscdMZvjGKALiEZ_hOWM-hYssxn-klqd1R) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：exposed mcp sse server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Model Context Protocol (MCP) servers through the SSE API. MCP servers often provide administrative access to AI tools, LLM systems, or other automation infrastructure. Exposed MCP interfaces can lead to unauthorized access, information disclosure, and potential system compromise. This template detects a SSE server event stream and returns the messages endpoint which can be used to POST JSON-RPC 2.0 requests.

## PoC

```yaml
id: exposed-mcp-sse-server

info:
  name: MCP SSE API Exposed - Detect
  author: domwhewell-sage
  severity: unknown
  description: |
    Detects exposed Model Context Protocol (MCP) servers through the SSE API. MCP servers often provide administrative access to AI tools, LLM systems, or other automation infrastructure. Exposed MCP interfaces can lead to unauthorized access, information disclosure, and potential system compromise. This template detects a SSE server event stream and returns the messages endpoint which can be used to POST JSON-RPC 2.0 requests.
  reference:
    - https://modelcontextprotocol.io/specification/2024-11-05/basic/transports#http-with-sse
  metadata:
    verified: true
    max-requests: 2
    shodan-query: "text/event-stream"
  tags: mcp,devtools,exposure,api,ai,llm,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/sse"
    max-size: 100
    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200 && contains(content_type, 'text/event-stream')"
          - "status_code == 406 && contains(content_type, 'application/json')"
        condition: or

      - type: dsl
        dsl:
          - "contains(body, 'event: endpoint')"
          - "contains(body, 'Not Acceptable: Client must accept text/event-stream')"
        condition: or

    extractors:
      - type: regex
        name: message_endpoint
        regex:
          - 'data: ([/?_=a-zA-Z0-9-]+)'
# digest: 4b0a00483046022100eeae685f5b49cd0d4142345e206b1ef5342f2fea5afaa1b9c35575a7917ba4b1022100b9b92eaa4b3113344b9a19b099e339ed84cc81d58cc19e002cc39d6850b0706a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-mcp-sse-server-mcp-sse-api-exposed-detect.yaml`](../../pocs/2025/2025_exposed-mcp-sse-server-mcp-sse-api-exposed-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/exposed-mcp-sse-server.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://github.com/projectdiscovery/nuclei-templates/issues/12269
- https://medium.com/@domwhewell/exploring-model-context-protocol-mcp-bca7175347fd
- https://www.bitsight.com/blog/exposed-mcp-servers-reveal-new-ai-vulnerabilities
- https://www.knostic.ai/blog/find-mcp-server-shodan
- https://cve.imfht.com/poc_detail/bed385bf348a2b53326af0283b194411012f0fd8
