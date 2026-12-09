---
title: 'weaviate-exposure: Weaviate - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: weaviate exposure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/weaviate-exposure.yaml
biupoc_url: https://poc.biu.life/ti/HOB4ahdBvegz4C-AlvzyKzdolFXTLW4o_J0vcBM59N6vXk-pH_5UtjQ0zLpcZ2cN_hqR
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/weaviate-exposure.yaml
---

# weaviate-exposure: Weaviate - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HOB4ahdBvegz4C-AlvzyKzdolFXTLW4o_J0vcBM59N6vXk-pH_5UtjQ0zLpcZ2cN_hqR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：weaviate exposure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detected an exposed Weaviate instance by accessing its API endpoints. Verified exposure by identifying meta information, schema details, and specific endpoint references in the response, confirming that the instance was publicly accessible.

## PoC

```yaml
id: weaviate-exposure

info:
  name: Weaviate - Exposure
  author: DhiyaneshDk
  severity: low
  description: |
    Detected an exposed Weaviate instance by accessing its API endpoints. Verified exposure by identifying meta information, schema details, and specific endpoint references in the response, confirming that the instance was publicly accessible.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Weaviate"
  tags: weaviate,exposure,api,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/v1/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Meta information about this instance/cluster"
          - "view complete schema"
        condition: and

      - type: regex
        part: body
        regex:
          - "\"href\":\"/v1/schema\""

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100db470cee0b1eb4b64fa065f99a5f35f076b7cc1ee1b6c3c82ae2710895e73b190220342808cfe1e9a37a06998882326dfc8b2a7b90bb5330845cc4db9d7b5548f414:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_weaviate-exposure-weaviate-exposure.yaml`](../../pocs/2025/2025_weaviate-exposure-weaviate-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/weaviate-exposure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/weaviate-exposure.yaml
