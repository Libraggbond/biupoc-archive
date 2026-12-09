---
title: 'suitecrm-installer: SuiteCRM Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: salesagility
product: suitecrm-installer SuiteCRM Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/suitecrm-installer.yaml
biupoc_url: https://poc.biu.life/ti/3nLoKFlmZzsuD7yIn98cu03or1rFbhinvQ8zM-ICAb9eibXuIm4X45Z5ZCCkV-k0LroxUwn80XoY43iyiZk
references:
- https://www.scribd.com/document/750003702/nykaa
- https://docs.suitecrm.com/admin/installation-guide/downloading-installing/
- https://docs.suitecrm.com/8.x/admin/installation-guide/downloading-installing/
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.suitecrm.com/admin/installation-guide/
- https://community.suitecrm.com/t/installing-suitecrm-8-6-on-siteground/92461
---

# suitecrm-installer: SuiteCRM Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3nLoKFlmZzsuD7yIn98cu03or1rFbhinvQ8zM-ICAb9eibXuIm4X45Z5ZCCkV-k0LroxUwn80XoY43iyiZk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：suitecrm-installer SuiteCRM Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SuiteCRM is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: suitecrm-installer

info:
  name: SuiteCRM Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: SuiteCRM is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:salesagility:suitecrm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: salesagility
    product: suitecrm
    shodan-query: title:"SuiteCRM"
  tags: misconfig,suitecrm,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "SuiteCRM Setup Wizard:"
          - "Checking Environment"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a004630440220632c8864e715ef69fe48239e6b5690f093b533f65be2b62aba0c0ba6db2983e1022052cc456846a83bb152d206bce0ee3f6400cbf8c5c82c1b65465c5d9b4c49a564:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_suitecrm-installer-suitecrm-installer-exposure.yaml`](../../pocs/2025/2025_suitecrm-installer-suitecrm-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/suitecrm-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://docs.suitecrm.com/admin/installation-guide/downloading-installing/
- https://docs.suitecrm.com/8.x/admin/installation-guide/downloading-installing/
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.suitecrm.com/admin/installation-guide/
- https://community.suitecrm.com/t/installing-suitecrm-8-6-on-siteground/92461
