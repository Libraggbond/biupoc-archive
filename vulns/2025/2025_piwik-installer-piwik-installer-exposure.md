---
title: 'piwik-installer: Piwik Installer Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: piwik-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/piwik-installer.yaml
biupoc_url: https://poc.biu.life/ti/4yN1BjUyErct7S9vg-SIiTbFQAZXr1BSwnxWfxQwcHT3sNwEU-cL7gP1hLohUXsGdG27E3NA4Sk
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/piwik-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
---

# piwik-installer: Piwik Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4yN1BjUyErct7S9vg-SIiTbFQAZXr1BSwnxWfxQwcHT3sNwEU-cL7gP1hLohUXsGdG27E3NA4Sk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：piwik-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Piwik is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: piwik-installer

info:
  name: Piwik Installer Exposure
  author: DhiyaneshDk
  severity: low
  description: Piwik is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Piwik &rsaquo; Installation"
  tags: misconfig,piwik,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Piwik"
          - "Installation status"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f967ce86aaf4e1c63485215fd5917710bea1484bb6241499b7824aa79afd6924022006e45d5d19803849b1d5293932d65829cd05427fc7e212df54ec086b5da61c11:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_piwik-installer-piwik-installer-exposure.yaml`](../../pocs/2025/2025_piwik-installer-piwik-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/piwik-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/piwik-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
