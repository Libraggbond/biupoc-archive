---
title: 'easy-wi-installer: Easy-WI Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: easy-wi-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/easy-wi-installer.yaml
biupoc_url: https://poc.biu.life/ti/EjSouIMKytmqZdwqRVS1tMDQXzR9b-TBMSX6BJQHJ7k_aNJgIVF7uC4hsuqbP792oQMaOsL7aUgCQs5W6xnkZceMkKK0YBCh
references:
- https://github.com/easy-wi/installer
- https://easy-wi.com/en/installation/web-interface/
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/easy-wi/installer/blob/master/easy-wi_install.sh
- https://easy-wi.com/en/downloads/
---

# easy-wi-installer: Easy-WI Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EjSouIMKytmqZdwqRVS1tMDQXzR9b-TBMSX6BJQHJ7k_aNJgIVF7uC4hsuqbP792oQMaOsL7aUgCQs5W6xnkZceMkKK0YBCh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：easy-wi-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Easy-WI is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: easy-wi-installer

info:
  name: Easy-WI Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Easy-WI is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="Easy-WI Installer"
  tags: misconfig,exposure,install,easy-wi,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/install.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Welcome to the Easy-WI installer!"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100dbcdae14c9f9548d8c909e6cfd5bec7e6365c1352bf4a3c18da57980aa877ee8022100b7bc18f95db7887be8719e701310611f5fe6703e4dadb00be6368f9c6a7e2bb3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_easy-wi-installer-easy-wi-installation-page-exposure.yaml`](../../pocs/2025/2025_easy-wi-installer-easy-wi-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/easy-wi-installer.yaml
- https://github.com/easy-wi/installer
- https://easy-wi.com/en/installation/web-interface/
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/easy-wi/installer/blob/master/easy-wi_install.sh
- https://easy-wi.com/en/downloads/
