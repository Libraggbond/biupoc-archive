---
title: 'postrest-api-exposure: PostgREST API Server - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: PostgREST API Server
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/postrest-api-exposure.yaml
biupoc_url: https://poc.biu.life/ti/6HmiaW-49IL_lpYVfWaihQqU3JVmYwhSKFql3EkTwVYHsVC2AE4yBWMGSPhFitQlGrvDcqUcOniJuqK7WPX6zErVlMmI7aniZg
references:
- https://s4e.io/tools/postgrest-api-server-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/postgrest-api-server-exposure_28217
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-29
---

# postrest-api-exposure: PostgREST API Server - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6HmiaW-49IL_lpYVfWaihQqU3JVmYwhSKFql3EkTwVYHsVC2AE4yBWMGSPhFitQlGrvDcqUcOniJuqK7WPX6zErVlMmI7aniZg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：PostgREST API Server
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

PostgREST API Server was detected and appeared to be accessible without authentication.

## PoC

```yaml
id: postrest-api-exposure

info:
  name: PostgREST API Server  - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    PostgREST API Server was detected and appeared to be accessible without authentication.
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"PostgREST"
  tags: postgrest,misconfig,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "PostgREST API","pgrst.object")'
          - 'status_code == 200'
        condition: and
# digest: 490a0046304402207751a82158353931b1cb9ab80ca4ffcd844ad4420a124e4b268a98119b96414e02207dd920eec609e2a1038c65534d646da12d365d9ea39d7339b741dd1e3df534c1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_postrest-api-exposure-postgrest-api-server-exposure.yaml`](../../pocs/2025/2025_postrest-api-exposure-postgrest-api-server-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/postrest-api-exposure.yaml
- https://s4e.io/tools/postgrest-api-server-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/postgrest-api-server-exposure_28217
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-29
