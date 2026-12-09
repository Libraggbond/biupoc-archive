---
title: 'profittrailer-installer: ProfitTrailer Setup Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ProfitTrailer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/profittrailer-installer.yaml
biupoc_url: https://poc.biu.life/ti/NXJYlnI6FuD0ldBzVPdCFj5YjnoeE34AQWItbFA6tLJifrgrDQU9i9gk-7CueKAbA31dIEfEurOm4OvWEvp-3s2JISRvmhnOdwUG
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/profittrailer-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://wiki.profittrailer.com/en/initial_setup
- https://profittrailer.com/
---

# profittrailer-installer: ProfitTrailer Setup Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NXJYlnI6FuD0ldBzVPdCFj5YjnoeE34AQWItbFA6tLJifrgrDQU9i9gk-7CueKAbA31dIEfEurOm4OvWEvp-3s2JISRvmhnOdwUG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ProfitTrailer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed ProfitTrailer Setup page.

## PoC

```yaml
id: profittrailer-installer

info:
  name: ProfitTrailer Setup Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed ProfitTrailer Setup page.
  reference:
    - https://profittrailer.com/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"ProfitTrailer Setup"
  tags: misconfig,install,exposure,profittrailer,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup/license"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "ProfitTrailer Setup"

      - type: status
        status:
          - 200
# digest: 490a00463044022069a21a8126e670fba6ba177f2ca6d7fcb745298056412671200ffe2c6222f6d702204caaa0da7f880f968051cae1ff6b5b63009b979dde0396c8b4d60a83d12d9de0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_profittrailer-installer-profittrailer-setup-page-exposure.yaml`](../../pocs/2025/2025_profittrailer-installer-profittrailer-setup-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/profittrailer-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/profittrailer-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://wiki.profittrailer.com/en/initial_setup
- https://profittrailer.com/
