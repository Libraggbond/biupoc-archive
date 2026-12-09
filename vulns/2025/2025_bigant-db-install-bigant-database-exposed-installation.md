---
title: 'bigant-db-install: Bigant DataBase - Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Bigant DataBase
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/bigant-db-install.yaml
biupoc_url: https://poc.biu.life/ti/usPx7m6lx6CQU3V6HORtazG_iU1mHGvcS5nRgp17xP4TJ7BGAoLiaAl1X2E9dTgnyprqhUZYHzn1Yi78gJkQMbV8OnkjUN2KYnQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/bigant-database-exposed-installation_27278
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://cve.imfht.com/poc_detail/9b48e86a99bf90de26065439a4338ab80f6b9868
- https://vulncheck.com/blog/bigant-cve-2025-0364
- https://www.bigantsoft.com/support/faq/2-1_How_to_install_and_run_BigAnt_server_Start-up_Manual.html
---

# bigant-db-install: Bigant DataBase - Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/usPx7m6lx6CQU3V6HORtazG_iU1mHGvcS5nRgp17xP4TJ7BGAoLiaAl1X2E9dTgnyprqhUZYHzn1Yi78gJkQMbV8OnkjUN2KYnQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Bigant DataBase
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Bigant DataBase Installation page exposure due to misconfiguration.

## PoC

```yaml
id: bigant-db-install

info:
  name: Bigant DataBase - Exposed Installation
  author: pussycat0x
  severity: high
  description: |
    Bigant DataBase Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    fofa-query: body="BigAntSetup"
    max-request: 1
  tags: misconfig,install,bigant,database,vuln

http:
  - raw:
      - |
        GET /install/update.html  HTTP/1.1
        Host: {{Hostname}}

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "BigAnt Database Upgrade Wizard1"
          - "//DB-MS"
          - "<title>BigAntSetup"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ae56518704ac7f17e64b58e3535721c052df197758bc3ddb8db483acd3e7872c0221009c928202df58248847dd980f3ab300f2c56e4582cefdad33303906871fb3dc81:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_bigant-db-install-bigant-database-exposed-installation.yaml`](../../pocs/2025/2025_bigant-db-install-bigant-database-exposed-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/bigant-db-install.yaml
- https://pentest-tools.com/vulnerabilities-exploits/bigant-database-exposed-installation_27278
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://cve.imfht.com/poc_detail/9b48e86a99bf90de26065439a4338ab80f6b9868
- https://vulncheck.com/blog/bigant-cve-2025-0364
- https://www.bigantsoft.com/support/faq/2-1_How_to_install_and_run_BigAnt_server_Start-up_Manual.html
