---
title: 'microweber-install: Microweber Exposed Installation - Detected'
cve: ''
severity: 高危
type: ''
vendor: microweber
product: Microweber
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/microweber-install.yaml
biupoc_url: https://poc.biu.life/ti/w3pco_uz3lCnwckRSKCqkreQIgW0_qUoeNETbnpVCTlQdhOYXb4-bGaRphoYuIyY3c4HIiTE6BDq8rPw8YCWb7yYCAaaS2EOMCA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/microweber/microweber-install.yaml
---

# microweber-install: Microweber Exposed Installation - Detected

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w3pco_uz3lCnwckRSKCqkreQIgW0_qUoeNETbnpVCTlQdhOYXb4-bGaRphoYuIyY3c4HIiTE6BDq8rPw8YCWb7yYCAaaS2EOMCA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Microweber
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Microweber Installation page was exposed.

## PoC

```yaml
id: microweber-install

info:
  name: Microweber Exposed Installation - Detected
  author: pussycat0x
  severity: high
  description: |
    Microweber Installation page was exposed.
  metadata:
    verified: true
    max-request: 1
  tags: misconfig,microweber,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Installation</title>'
          - 'Database Server'
          - 'Login Information'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220788990bfc05a0bb47967596f322108c0809408cc87434da0b0df5e27bb50bfd5022100eb87dc45773908492bb91e748de83a3c64cb0045f52a077040354425cade1f3f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_microweber-install-microweber-exposed-installation-detected.yaml`](../../pocs/2025/2025_microweber-install-microweber-exposed-installation-detected.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/microweber-install.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/microweber/microweber-install.yaml
