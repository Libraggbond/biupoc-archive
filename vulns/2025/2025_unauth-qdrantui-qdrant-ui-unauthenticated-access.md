---
title: 'unauth-qdrantui: Qdrant UI - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Qdrant UI
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-qdrantui.yaml
biupoc_url: https://poc.biu.life/ti/H87cA8rqOZuBmaoyj3UX6GZi4mQSKt-5cXx_EOumRKdhWcTAxM4OT6Z8ok6YdY9yoSIiR_ReRt-YVdzOvzfD3cZr4F0
references:
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://pentest-tools.com/vulnerabilities-exploits/qdrant-ui-unauthenticated-access_28216
- https://cve.imfht.com/poc_detail/55799768d374e79fdb9894cf51944cbde1f0f42e
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-29
- https://github.com/projectdiscovery/nuclei-templates
---

# unauth-qdrantui: Qdrant UI - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H87cA8rqOZuBmaoyj3UX6GZi4mQSKt-5cXx_EOumRKdhWcTAxM4OT6Z8ok6YdY9yoSIiR_ReRt-YVdzOvzfD3cZr4F0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Qdrant UI
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Qdrant UI Dashboard was detected and appeared to be accessible without authentication.

## PoC

```yaml
id: unauth-qdrantui

info:
  name: Qdrant UI - Unauthenticated Access
  author: DhiyaneshDk
  severity: high
  description: |
    Qdrant UI Dashboard was detected and appeared to be accessible without authentication.
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"qdrant - vector search engine"
  tags: qdrant,misconfig,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/collections"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "\"result\":{", "\"collections\":[", "\"status\":\"ok\"")'
          - 'status_code == 200'
        condition: and
# digest: 4b0a00483046022100b68d743e3af5372fe68f48f04d894304aa7327dd59f613fc775ad806fd9bc37b02210090ceb01d8f86d3d590791c70c51f9cf58bfc9c2aa9406de6ba319a58057cb26d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-qdrantui-qdrant-ui-unauthenticated-access.yaml`](../../pocs/2025/2025_unauth-qdrantui-qdrant-ui-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-qdrantui.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://pentest-tools.com/vulnerabilities-exploits/qdrant-ui-unauthenticated-access_28216
- https://cve.imfht.com/poc_detail/55799768d374e79fdb9894cf51944cbde1f0f42e
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-29
- https://github.com/projectdiscovery/nuclei-templates
