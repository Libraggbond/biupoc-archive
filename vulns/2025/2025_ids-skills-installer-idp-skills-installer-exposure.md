---
title: 'ids-skills-installer: IDP Skills Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: IDP Skills Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ids-skills-installer.yaml
biupoc_url: https://poc.biu.life/ti/f7CgEh_qpZhRb9mvIYC2JlQ2jENu_15KVVjc0nNMSSGFo03IdVHXBMKlzuLgvn_5BPj2ydZYQ-C5pOGxEE4SQJylsg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/ids-skills-installer.yaml
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/nullfuzz-pentest/shodan-dorks
- https://github.com/null7xx/shodan-dorks
---

# ids-skills-installer: IDP Skills Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f7CgEh_qpZhRb9mvIYC2JlQ2jENu_15KVVjc0nNMSSGFo03IdVHXBMKlzuLgvn_5BPj2ydZYQ-C5pOGxEE4SQJylsg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：IDP Skills Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for the presence of an IDS Skills Installer page.

## PoC

```yaml
id: ids-skills-installer

info:
  name: IDP Skills Installer - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Checks for the presence of an IDS Skills Installer page.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"IDP Skills Installer"
  tags: install,ids,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/#/install/main"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>IDP Skills Installer</title>"

      - type: status
        status:
          - 200
# digest: 490a004630440220185a78b7c2ff01cacb715e3dd28bd6b9df1e447c32daff3abf5f8e0ff539210302203f9d5da296db78b385e39bc6afeff65d63c9effa2c0e7f3ea725f1e29613ea90:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ids-skills-installer-idp-skills-installer-exposure.yaml`](../../pocs/2025/2025_ids-skills-installer-idp-skills-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ids-skills-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/ids-skills-installer.yaml
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/nullfuzz-pentest/shodan-dorks
- https://github.com/null7xx/shodan-dorks
