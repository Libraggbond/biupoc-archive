---
title: 'smtp4dev-interface-exposed: SMTP4Dev Interface - Exposed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: smtp4dev
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/smtp4dev-interface-exposed.yaml
biupoc_url: https://poc.biu.life/ti/BDkBM_vKKqRiVUKBWCGqjaopT51BGzghXRftyUmGFgMYk-AOyUXyDwIsRm2QVybLmWb_PbvqJzFUcAzpou70ekX8GdpL
references:
- https://pentest-tools.com/vulnerabilities-exploits/smtp4dev-interface-exposed_26998
- https://cve.imfht.com/poc_detail/7c47a68ca329b201691727b7c25b00131c880318
- https://github.com/rnwood/smtp4dev
- https://github.com/rnwood/smtp4dev/blob/master/docs/Docker-Security.md
- https://www.mailslurp.com/blog/a-guide-to-smtp4dev/
- https://mailosaur.com/blog/a-guide-to-smtp4dev
- https://smtp4dev.com/
---

# smtp4dev-interface-exposed: SMTP4Dev Interface - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BDkBM_vKKqRiVUKBWCGqjaopT51BGzghXRftyUmGFgMYk-AOyUXyDwIsRm2QVybLmWb_PbvqJzFUcAzpou70ekX8GdpL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：smtp4dev
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Publicly exposed smtp4dev interface allowing access to intercepted emails and test configurations.

## PoC

```yaml
id: smtp4dev-interface-exposed

info:
  name: SMTP4Dev Interface - Exposed
  author: DhiyaneshDk
  severity: high
  description: |
    Publicly exposed smtp4dev interface allowing access to intercepted emails and test configurations.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"smtp4dev"
  tags: smtp4dev,misconfig,exposure,mail,interface,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>smtp4dev</title>"
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100872872eefbf60c7b46a6805781f196d2cd31f4f619fa1c27a42d684f67dd56b20220613b922dcebdfae8740b68d898ace83693456ea9a2c94e052e0095dbe5a2abf5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smtp4dev-interface-exposed-smtp4dev-interface-exposed.yaml`](../../pocs/2025/2025_smtp4dev-interface-exposed-smtp4dev-interface-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/smtp4dev-interface-exposed.yaml
- https://pentest-tools.com/vulnerabilities-exploits/smtp4dev-interface-exposed_26998
- https://cve.imfht.com/poc_detail/7c47a68ca329b201691727b7c25b00131c880318
- https://github.com/rnwood/smtp4dev
- https://github.com/rnwood/smtp4dev/blob/master/docs/Docker-Security.md
- https://www.mailslurp.com/blog/a-guide-to-smtp4dev/
- https://mailosaur.com/blog/a-guide-to-smtp4dev
- https://smtp4dev.com/
