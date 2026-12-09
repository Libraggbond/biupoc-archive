---
title: 'manage-cabinet-register: Manage Cabinet Register - Exposed'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Manage Cabinet Register
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/manage-cabinet-register.yaml
biupoc_url: https://poc.biu.life/ti/HQw8GTZ0UuooDeWUKIg-4xJmjJy947d2kJCYdddslni9-KcI_-DFADx_5N1INstKxpUHgRZrPA__xz9wotSRIo8Uz1QW
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/manage-cabinet-register.yaml
- https://s4e.io/tools/manage-cabinet-register-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.3
---

# manage-cabinet-register: Manage Cabinet Register - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HQw8GTZ0UuooDeWUKIg-4xJmjJy947d2kJCYdddslni9-KcI_-DFADx_5N1INstKxpUHgRZrPA__xz9wotSRIo8Uz1QW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Manage Cabinet Register
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The path to the Cabinet Storage is omniapp/pages/cabinet/managecabinet.jsf?Action=1. If exposed, it gives an attacker insight into information such as Storage Volume Name, Cabinet Name, it's alias, Deployed AppServer IP Address and Port

## PoC

```yaml
id: manage-cabinet-register

info:
  name: Manage Cabinet Register - Exposed
  author: noel
  severity: low
  description: |
   The path to the Cabinet Storage is omniapp/pages/cabinet/managecabinet.jsf?Action=1. If exposed, it gives an attacker insight into information such as Storage Volume Name, Cabinet Name, it's alias, Deployed AppServer IP Address and Port
  reference:
    - https://www.edms-consultants.com/newgen-rlos/
  metadata:
    verified: true
    shodan-query: html:"omniapp"
    max-request: 1
  tags: misconfig,cabinet,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/omniapp/pages/cabinet/managecabinet.jsf?Action=1'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Manage Cabinet [Register Cabinet]'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d89d4f1255e0bff102551c35df7a80f046565ddd8801fe1076a1cbf92716f3b4022100bc3966f064ae692d239dba86f54909f99a8343e64ad2e73b6408c1f164b3c5b4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_manage-cabinet-register-manage-cabinet-register-exposed.yaml`](../../pocs/2025/2025_manage-cabinet-register-manage-cabinet-register-exposed.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/manage-cabinet-register.yaml
- https://s4e.io/tools/manage-cabinet-register-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.3
