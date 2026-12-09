---
title: 'joomla-installer: Joomla! Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: joomla
product: Joomla Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/joomla-installer.yaml
biupoc_url: https://poc.biu.life/ti/Q3r1SqrGzHzNy3QJuj5ewQ5qcdagvLJ_Dn54Zux-VgPJv8AEO8JjaH0xxYLF-unZLam8ml5ZJjNHHA
references:
- https://www.scribd.com/document/750003702/nykaa
- https://hackertarget.com/joomla-security-testing-guide/
- https://docs.joomla.org/Special:MyLanguage/Security_Checklist/Joomla!_Setup
- https://www.acunetix.com/vulnerabilities/web/joomla-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2011-2889/
---

# joomla-installer: Joomla! Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q3r1SqrGzHzNy3QJuj5ewQ5qcdagvLJ_Dn54Zux-VgPJv8AEO8JjaH0xxYLF-unZLam8ml5ZJjNHHA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Joomla Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Joomla is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: joomla-installer

info:
  name: Joomla! Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: Joomla is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:joomla:joomla\\!:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: joomla
    product: joomla\\!
    shodan-query: title:"Joomla Web Installer"
  tags: misconfig,joomla,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/installation/index.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Joomla! Web Installer'
          - 'Configuration'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a004730450220262913fe900fe8c99b87f80ac66c94ab3bddef40bba41be1f2751223666f7f9c022100ebd071469ac98c51cbe2dec30435d96d26432888cb0d9a6a401cf60493b97c3b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_joomla-installer-joomla-installer-exposure.yaml`](../../pocs/2025/2025_joomla-installer-joomla-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/joomla-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://hackertarget.com/joomla-security-testing-guide/
- https://docs.joomla.org/Special:MyLanguage/Security_Checklist/Joomla!_Setup
- https://www.acunetix.com/vulnerabilities/web/joomla-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2011-2889/
