---
title: 'langflow-api-exposure: Langflow - Unauthenticated API Exposure'
cve: ''
severity: 高危
type: ''
vendor: langflow-ai
product: langflow
published: '2026-09-17'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/langflow-api-exposure.yaml
biupoc_url: https://poc.biu.life/ti/m-ls97kpepUJImCTm5eYKcXFV11ZbCCKcdnMHMCWc6DVYcwqEbbJmP7r25v6Qkx0pn7Gt-lLzUmWa-gMb6OBAe573lLxBawJhYRyWA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/langflow-api-exposure.yaml
---

# langflow-api-exposure: Langflow - Unauthenticated API Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m-ls97kpepUJImCTm5eYKcXFV11ZbCCKcdnMHMCWc6DVYcwqEbbJmP7r25v6Qkx0pn7Gt-lLzUmWa-gMb6OBAe573lLxBawJhYRyWA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：langflow
- **收录日期**：2026-09-17
- **PoC 状态**：Public

## 描述

Langflow instance is exposed without authentication, allowing unauthorized access to custom LLM flows and component node structures.

## PoC

```yaml
id: langflow-api-exposure

info:
  name: Langflow - Unauthenticated API Exposure
  author: comradezephyr
  severity: high
  description: |
    Langflow instance is exposed without authentication, allowing unauthorized access to custom LLM flows and component node structures.
  reference:
    - https://github.com/langflow-ai/langflow
    - https://docs.langflow.org/
  metadata:
    verified: true
    max-request: 1
    vendor: langflow-ai
    product: langflow
    shodan-query: title:"Langflow"
  tags: langflow,exposure,unauth,mlops,ai,llm

http:
  - raw:
      - |
        GET /api/v1/flows/ HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'contains(body, "\"is_component\"") && contains(body, "\"data\"")'
          - 'status_code == 200'
        condition: and

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '"name"\s*:\s*"([^"]+)"'
# digest: 490a0046304402205788399388e987d2ec18b508f778d63059ca38eb4d831dde2e472b6fa5d115fd0220377af206a407bf9d248d07df712ac2d0538e3edb746520066c42c8d80dde9e7e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_langflow-api-exposure-langflow-unauthenticated-api-exposure.yaml`](../../pocs/2026/2026_langflow-api-exposure-langflow-unauthenticated-api-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/langflow-api-exposure.yaml
