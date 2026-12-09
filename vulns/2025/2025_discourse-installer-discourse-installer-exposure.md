---
title: 'discourse-installer: Discourse Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: discourse
product: discourse installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/discourse-installer.yaml
biupoc_url: https://poc.biu.life/ti/lVEGgolH7vLwAAxoaPkvr1jHXZTQ3Sp6yYNrXsHdV2Z-MunDMJyrws2tfe11iDHp-9V6CJ_oDKYAhgJB
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/discourse-installer.yaml
- https://blog.detectify.com/product-updates/group-assets-from-domains-to-technologies/
- https://github.com/projectdiscovery/nuclei-templates
---

# discourse-installer: Discourse Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lVEGgolH7vLwAAxoaPkvr1jHXZTQ3Sp6yYNrXsHdV2Z-MunDMJyrws2tfe11iDHp-9V6CJ_oDKYAhgJB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：discourse installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Discourse is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: discourse-installer

info:
  name: Discourse Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: Discourse is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:discourse:discourse:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: discourse
    product: discourse
    shodan-query: title:"Discourse Setup"
  tags: misconfig,discourse,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/finish-installation/register'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Discourse Setup'
          - 'Register Admin Account'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a004630440220258dd141bd30687870bf553780d453d71be264213d235e9cb270f5998ededf8f02206ba104ab8b5d3983f90b68f7279f85c2260826c9e795bc92c1488e27456a3b46:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_discourse-installer-discourse-installer-exposure.yaml`](../../pocs/2025/2025_discourse-installer-discourse-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/discourse-installer.yaml
- https://blog.detectify.com/product-updates/group-assets-from-domains-to-technologies/
- https://github.com/projectdiscovery/nuclei-templates
