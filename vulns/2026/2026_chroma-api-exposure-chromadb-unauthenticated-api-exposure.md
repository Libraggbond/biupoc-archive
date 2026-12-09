---
title: 'chroma-api-exposure: ChromaDB - Unauthenticated API Exposure'
cve: ''
severity: 中危
type: ''
vendor: chroma-core
product: ChromaDB
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/chroma-api-exposure.yaml
biupoc_url: https://poc.biu.life/ti/GA98KXCK0g997scsIKuq96cGK5UCm5dsFf2Ht_1Zjw4lx4via7spmqpP5KhniziwxbokjqlwKq3fscklYb3_iH8pQZJPsZ2IRtfSPw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/chroma-api-exposure.yaml
- https://www.upguard.com/blog/open-chroma-databases-ai-attack-surface
- https://www.trendmicro.com/vinfo/de/security/news/threat-landscape/trend-micro-state-of-ai-security-report-1h-2025
- https://oobskulden.com/2026/03/we-gave-our-ai-stack-a-memory.-heres-everything-thats-wrong-with-it./
- https://cloud.projectdiscovery.io/?template=chroma-api-exposure
- https://echelongraph.io/ai-threat-map
- https://blog.amikos.tech/secure-your-chroma-db-instance-part-1-authentication-c2f1979e7c19
- https://ramnode.com/guides/chromadb
---

# chroma-api-exposure: ChromaDB - Unauthenticated API Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GA98KXCK0g997scsIKuq96cGK5UCm5dsFf2Ht_1Zjw4lx4via7spmqpP5KhniziwxbokjqlwKq3fscklYb3_iH8pQZJPsZ2IRtfSPw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ChromaDB
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

ChromaDB runs without authentication by default, exposing the API edpoint to anyone and allowing unauthorized access to read.

## PoC

```yaml
id: chroma-api-exposure

info:
  name: ChromaDB - Unauthenticated API Exposure
  author: pussycat0x,DevamShah
  severity: medium
  description: |
    ChromaDB runs without authentication by default, exposing the API edpoint to anyone and allowing unauthorized access to read.
  reference:
    - https://github.com/chroma-core/chroma
    - https://docs.trychroma.com/docs/run-chroma/chroma-server/security
  metadata:
    verified: true
    max-request: 2
    shodan-query: '"ChromaDB"'
    product: chromadb
    vendor: chroma-core
  tags: chromadb,exposure,misconfig,unauth,ai,ml,vectordb

http:
  - raw:
      - |
        GET /api/v2/tenants/default_tenant/databases/default_database/collections HTTP/1.1
        Host: {{Hostname}}
        Accept: application/json

      - |
        GET /api/v1/collections HTTP/1.1
        Host: {{Hostname}}
        Accept: application/json

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - status_code == 200
          - contains_all(body, "configuration_json","hnsw_configuration","log_position")
        condition: and
# digest: 490a00463044022028302e2cd1831fa746528fcca287cf7bcc567e170f6204201609d316188eab8d022031224a12fbc38f99b9ff7e71c36b5632a5b7dcc804799919918432c055982a61:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_chroma-api-exposure-chromadb-unauthenticated-api-exposure.yaml`](../../pocs/2026/2026_chroma-api-exposure-chromadb-unauthenticated-api-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/chroma-api-exposure.yaml
- https://www.upguard.com/blog/open-chroma-databases-ai-attack-surface
- https://www.trendmicro.com/vinfo/de/security/news/threat-landscape/trend-micro-state-of-ai-security-report-1h-2025
- https://oobskulden.com/2026/03/we-gave-our-ai-stack-a-memory.-heres-everything-thats-wrong-with-it./
- https://cloud.projectdiscovery.io/?template=chroma-api-exposure
- https://echelongraph.io/ai-threat-map
- https://blog.amikos.tech/secure-your-chroma-db-instance-part-1-authentication-c2f1979e7c19
- https://ramnode.com/guides/chromadb
