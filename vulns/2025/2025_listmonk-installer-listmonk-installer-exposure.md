---
title: 'listmonk-installer: Listmonk Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Listmonk
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/listmonk-installer.yaml
biupoc_url: https://poc.biu.life/ti/UsXjFKlzm28g8do5O7shR1ZI8KwV0-o07ajFEr7i8Xl_e0udY8NNOV6sWaaYWmlaysxotRkhrmz5tiA
references:
- https://pentest-tools.com/vulnerabilities-exploits/listmonk-installer-exposure_26996
- https://cve.imfht.com/poc_detail/87f73865fd290b754d1de59d8827b29e602867d9
---

# listmonk-installer: Listmonk Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UsXjFKlzm28g8do5O7shR1ZI8KwV0-o07ajFEr7i8Xl_e0udY8NNOV6sWaaYWmlaysxotRkhrmz5tiA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Listmonk
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Listmonk is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: listmonk-installer

info:
  name: Listmonk Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Listmonk is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Listmonk"
  tags: misconfig,listmonk,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/admin/login?next=%2Fadmin'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'This is a fresh install'
          - 'Super Admin account'
          - 'listmonk'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009bec7407940a15a449d84a970f6ac847247517108a0059d1187c26fd70ec6e370220661b014fee7940d79e3227d8414b4b657ceaca330d0b92b8600202dd5e7f8d6e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_listmonk-installer-listmonk-installer-exposure.yaml`](../../pocs/2025/2025_listmonk-installer-listmonk-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/listmonk-installer.yaml
- https://pentest-tools.com/vulnerabilities-exploits/listmonk-installer-exposure_26996
- https://cve.imfht.com/poc_detail/87f73865fd290b754d1de59d8827b29e602867d9
