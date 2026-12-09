---
title: 'request-baskets-exposure: Request Baskets - Exposure'
cve: ''
severity: 低危
type: ''
vendor: rbaskets
product: Request Baskets
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/request-baskets-exposure.yaml
biupoc_url: https://poc.biu.life/ti/YwghHUKqSzc-HAzK2gChXT_M5i2HAe7gNwezZOTZ_YykB5_kNUUz1V0p2UkkmGOEZTw-4BYJL2kQe31FOlY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/request-baskets-exposure.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2023-27163
- https://github.com/entr0pie/CVE-2023-27163
- https://github.com/darklynx/request-baskets/issues/91
- https://github.com/advisories/GHSA-58g2-vgpg-335q
- https://medium.com/@li_allouche/request-baskets-1-2-1-server-side-request-forgery-cve-2023-27163-2bab94f201f7
- https://infosecwriteups.com/exploit-analysis-request-baskets-v1-2-1-server-side-request-forgery-ssrf-688fffd1f424
- https://www.huntress.com/threat-library/vulnerabilities/cve-2023-27163
---

# request-baskets-exposure: Request Baskets - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YwghHUKqSzc-HAzK2gChXT_M5i2HAe7gNwezZOTZ_YykB5_kNUUz1V0p2UkkmGOEZTw-4BYJL2kQe31FOlY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Request Baskets
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Request Baskets is exposed.

## PoC

```yaml
id: request-baskets-exposure

info:
  name: Request Baskets - Exposure
  author: DhiyaneshDk
  severity: low
  description: Request Baskets is exposed.
  reference:
    - https://notes.sjtu.edu.cn/s/MUUhEymt7#
    - https://github.com/entr0pie/CVE-2023-27163
  classification:
    cpe: cpe:2.3:a:rbaskets:request_baskets:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: rbaskets
    product: request_baskets
    shodan-query: html:"request-baskets"
  tags: misconfig,requests-baskets,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/web"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Request Baskets</title>'

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100bbcb1e40f06005271087e8996912c50a4a63e3a81016ada5709e23a913a199cd02200e4b5e6be743556083c24186157f141aa1872b0f9657aa124a253aeffe8a421b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_request-baskets-exposure-request-baskets-exposure.yaml`](../../pocs/2025/2025_request-baskets-exposure-request-baskets-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/request-baskets-exposure.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2023-27163
- https://github.com/entr0pie/CVE-2023-27163
- https://github.com/darklynx/request-baskets/issues/91
- https://github.com/advisories/GHSA-58g2-vgpg-335q
- https://medium.com/@li_allouche/request-baskets-1-2-1-server-side-request-forgery-cve-2023-27163-2bab94f201f7
- https://infosecwriteups.com/exploit-analysis-request-baskets-v1-2-1-server-side-request-forgery-ssrf-688fffd1f424
- https://www.huntress.com/threat-library/vulnerabilities/cve-2023-27163
