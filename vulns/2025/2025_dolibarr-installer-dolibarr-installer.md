---
title: 'dolibarr-installer: Dolibarr Installer'
cve: ''
severity: 高危
type: ''
vendor: dolibarr
product: Dolibarr Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dolibarr-installer.yaml
biupoc_url: https://poc.biu.life/ti/IDJm-oC1iDgqbyQtEBlH2ShlfDQ2Fz6w1BVZcgjj_14qaQEJB-hVwqWWT_mjTk7XmwA
references:
- https://www.dolibarr.org/downloads.php
- https://sourceforge.net/projects/dolibarr/files/Dolibarr%20installer%20for%20Windows%20(DoliWamp)/
- https://www.dolibarr.org/
- https://wiki.dolibarr.org/index.php/Installation_-_Upgrade
- https://sourceforge.net/projects/dolibarr/
- https://github.com/dolibarr/dolibarr
- https://wiki.dolibarr.org/index.php/Dolibarr_for_Windows_(DoliWamp)
- https://wiki.dolibarr.org/index.php/Manual_installation_on_Windows
---

# dolibarr-installer: Dolibarr Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IDJm-oC1iDgqbyQtEBlH2ShlfDQ2Fz6w1BVZcgjj_14qaQEJB-hVwqWWT_mjTk7XmwA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Dolibarr Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Dolibarr is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: dolibarr-installer

info:
  name: Dolibarr Installer
  author: pussycat0x
  severity: high
  description: Dolibarr is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:dolibarr:dolibarr_erp\\/crm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: dolibarr
    product: dolibarr_erp\\/crm
    shodan-query: title:"Dolibarr install or upgrade"
  tags: misconfig,exposure,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/index.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Dolibarr install or upgrade"
          - "browser language"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d8fdfdf8737f9bd7ab59972609c07d6c30a6ddc9df6723351038ca462e4d789f022100bea03924cfcd9d627e4dd5dd6bbe53ee796594010d05d379f58d749b68a44505:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dolibarr-installer-dolibarr-installer.yaml`](../../pocs/2025/2025_dolibarr-installer-dolibarr-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dolibarr-installer.yaml
- https://www.dolibarr.org/downloads.php
- https://sourceforge.net/projects/dolibarr/files/Dolibarr%20installer%20for%20Windows%20(DoliWamp)/
- https://www.dolibarr.org/
- https://wiki.dolibarr.org/index.php/Installation_-_Upgrade
- https://sourceforge.net/projects/dolibarr/
- https://github.com/dolibarr/dolibarr
- https://wiki.dolibarr.org/index.php/Dolibarr_for_Windows_(DoliWamp)
- https://wiki.dolibarr.org/index.php/Manual_installation_on_Windows
