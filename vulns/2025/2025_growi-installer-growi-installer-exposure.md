---
title: 'growi-installer: GROWI Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: weseek
product: GROWIInstaller
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/growi-installer.yaml
biupoc_url: https://poc.biu.life/ti/BJSFtoFHbPlNAhu9EikQkf10sSrXHgqUP-4Yy1kOZg15zg-XKZEDtHEdYJfljyf_L1Vqg_F4B4vFtY9BuA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/growi-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/misconfiguration/installer
- https://github.com/projectdiscovery/nuclei-templates
- https://mygit.osfipin.com/release/157148884
---

# growi-installer: GROWI Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BJSFtoFHbPlNAhu9EikQkf10sSrXHgqUP-4Yy1kOZg15zg-XKZEDtHEdYJfljyf_L1Vqg_F4B4vFtY9BuA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：GROWIInstaller
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for the presence of a GROWI Installer.

## PoC

```yaml
id: growi-installer

info:
  name: GROWI Installer - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Checks for the presence of a GROWI Installer.
  classification:
    cpe: cpe:2.3:a:weseek:growi:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: weseek
    product: growi
    shodan-query: html:"Installer - GROWI"
  tags: install,growi,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/installer"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Installer - GROWI</title>"

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008522cf7cff3ded3f35ba74159f365dffbbdfa174930b7f7c11cc35e0c104b89b022100db8448f4131a60f9208b8ea1fdbdaa1c55fc90be884b6a408e917745674a4b6b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_growi-installer-growi-installer-exposure.yaml`](../../pocs/2025/2025_growi-installer-growi-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/growi-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/misconfiguration/installer
- https://github.com/projectdiscovery/nuclei-templates
- https://mygit.osfipin.com/release/157148884
