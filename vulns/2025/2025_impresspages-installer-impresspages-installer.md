---
title: 'impresspages-installer: ImpressPages Installer'
cve: ''
severity: 低危
type: ''
vendor: impresspages
product: ImressPages Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/impresspages-installer.yaml
biupoc_url: https://poc.biu.life/ti/tULNseWALhV_WhaMSB8GVctlxYX2OGZORYLU52_CmpA_brbCGdt33gUQIPgCCo7Ajf0rGix1kcHo
references:
- https://www.impresspages.org/docs/installation
- https://github.com/impresspages/ImpressPages
- https://www.impresspages.org/
- https://www.impresspages.org/download
- https://www.softaculous.com/apps/cms/ImpressPages
- https://www.impresspages.org/plugin-install
- https://sourceforge.net/projects/impresspages/files/ImpressPages-1.0.7.zip/download
- https://en.wikipedia.org/wiki/ImpressPages
---

# impresspages-installer: ImpressPages Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tULNseWALhV_WhaMSB8GVctlxYX2OGZORYLU52_CmpA_brbCGdt33gUQIPgCCo7Ajf0rGix1kcHo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ImressPages Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ImpressPages is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: impresspages-installer

info:
  name: ImpressPages Installer
  author: pussycat0x
  severity: low
  description: ImpressPages is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:impresspages:impresspages_cms:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: impresspages
    product: impresspages_cms
    shodan-query: http.title:"ImpressPages installation wizard"
  tags: misconfig,exposure,install,impresspages,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "ImpressPages installation wizard"
          - "Configuration"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a004730450220251d0d9119b558e83fe101790040fa6f7b04316c1c8064f9b2a9b107295d6272022100d46352e27c7edee8f82d40b178017a0470166377b1115b6e74bc892e060f5834:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_impresspages-installer-impresspages-installer.yaml`](../../pocs/2025/2025_impresspages-installer-impresspages-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/impresspages-installer.yaml
- https://www.impresspages.org/docs/installation
- https://github.com/impresspages/ImpressPages
- https://www.impresspages.org/
- https://www.impresspages.org/download
- https://www.softaculous.com/apps/cms/ImpressPages
- https://www.impresspages.org/plugin-install
- https://sourceforge.net/projects/impresspages/files/ImpressPages-1.0.7.zip/download
- https://en.wikipedia.org/wiki/ImpressPages
