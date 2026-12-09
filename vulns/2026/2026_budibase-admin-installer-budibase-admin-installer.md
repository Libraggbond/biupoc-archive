---
title: 'budibase-admin-installer: Budibase - Admin Installer'
cve: ''
severity: 高危
type: ''
vendor: budibase
product: Budibase
published: '2026-06-17'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/budibase-admin-installer.yaml
biupoc_url: https://poc.biu.life/ti/-tjvkOpyDlhEGr_WcdVu2w0gEwTwIhzxjDycbHKERdJWyMxcjBRP6GkBbaOe72tu7kfjjb_hIupJHpvnHGA
references: []
---

# budibase-admin-installer: Budibase - Admin Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-tjvkOpyDlhEGr_WcdVu2w0gEwTwIhzxjDycbHKERdJWyMxcjBRP6GkBbaOe72tu7kfjjb_hIupJHpvnHGA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Budibase
- **收录日期**：2026-06-17
- **PoC 状态**：Public

## 描述

Detected Budibase admin setup checklist endpoint was publicly accessible with no admin user created, allowing unauthenticated users to complete setup and gain full platform control.

## PoC

```yaml
id: budibase-admin-installer

info:
  name: Budibase - Admin Installer
  author: 0x_Akoko
  severity: high
  description: |
    Detected Budibase admin setup checklist endpoint was publicly accessible with no admin user created, allowing unauthenticated users to complete setup and gain full platform control.
  reference:
    - https://github.com/Budibase/budibase
  metadata:
    verified: true
    max-request: 1
    vendor: budibase
    product: budibase
    fofa-query: app="Budibase"
    shodan-query: http.title:"Budibase"
  tags: exposure,setup,installer,budibase

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/global/configs/checklist"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains(header, "X-Budibase-Tenant-Id")'
          - 'contains_all(body, "\"adminUser\":{\"checked\":false", "\"smtp\"", "\"branding\"", "/builder/portal")'
        condition: and
# digest: 4b0a004830460221009af8b6a7e68523f5e6a95ff5f43fe3c3b6dda9f170881dc599d72178252c7b25022100df45ea55d37657dcd9186c6cfb07cf891e09662e4ba9278f77ff18e83b404a62:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_budibase-admin-installer-budibase-admin-installer.yaml`](../../pocs/2026/2026_budibase-admin-installer-budibase-admin-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/budibase-admin-installer.yaml
- 无
