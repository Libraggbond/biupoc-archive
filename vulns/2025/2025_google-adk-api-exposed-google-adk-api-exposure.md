---
title: 'google-adk-api-exposed: Google ADK API Exposure'
cve: ''
severity: ''
type: ''
vendor: ''
product: Google ADK
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/google-adk-api-exposed.yaml
biupoc_url: https://poc.biu.life/ti/hKgPsvt7GmtRdQ3EwcfGBdo3lD31iGYsHY0QuI6PorcnSxwx-czkS2PGjGO6VGn_sax9_agQhqUD7d90b6JpKGY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/google-adk-api-exposed.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/16049661093
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://cve.imfht.com/poc_detail/2402f948c4705f3339ee79dbc95c0e24a711f008
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/16049623617
---

# google-adk-api-exposed: Google ADK API Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hKgPsvt7GmtRdQ3EwcfGBdo3lD31iGYsHY0QuI6PorcnSxwx-czkS2PGjGO6VGn_sax9_agQhqUD7d90b6JpKGY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Google ADK
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the exposure of the Google Agent Development Kit (ADK) API, which may lead to sensitive information disclosure or unauthorized access.

## PoC

```yaml
id: google-adk-api-exposed

info:
  name: Google ADK API Exposure
  author: princechaddha
  severity: unknown
  description: |
    Detects the exposure of the Google Agent Development Kit (ADK) API, which may lead to sensitive information disclosure or unauthorized access.
  reference:
    - https://google.github.io/adk-docs/
    - https://github.com/google/adk-samples
  metadata:
    max-request: 1
    verified: true
  tags: adk,exposure,google,ai,agent,api,devops,discovery

http:
  - raw:
      - |
        POST /apps/my_sample_agent/users/{{randstr}}/sessions/s_123 HTTP/1.1
        Host: {{Hostname}}
        Content-Type: application/json

        {"state": {"key1": "value1", "key2": 42}}

    matchers:
      - type: word
        part: body
        words:
          - '","userId":"{{randstr}}"'
          - '{"id":"'
        condition: and
# digest: 4a0a0047304502206646aebb8c327db0b9f26c0477930c825c5fbe699c1cc19bcd4e6a79eaec1b76022100dcb8475a7b5699290f83f01a01a5c5ef35856dc2201c2e9c748d83a8b7d1467e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_google-adk-api-exposed-google-adk-api-exposure.yaml`](../../pocs/2025/2025_google-adk-api-exposed-google-adk-api-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/google-adk-api-exposed.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/16049661093
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://cve.imfht.com/poc_detail/2402f948c4705f3339ee79dbc95c0e24a711f008
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/16049623617
