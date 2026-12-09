---
title: 'octoprint-installer: OctoPrint Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: octoprint
product: octoprint
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/octoprint-installer.yaml
biupoc_url: https://poc.biu.life/ti/mGy2atYmCf23VOyZ4KKsxpiYfhE_WnzvHwNB8yQk5WtvFeFYpC0X37w2pmMaGOPhnxtuhMBKpSKC26TKekyjKceZ_h18rouv9sbG
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/octoprint-installer.yaml
- https://mygit.osfipin.com/release/157148884
- https://octoprint.org/download/
- https://github.com/projectdiscovery/nuclei-templates
---

# octoprint-installer: OctoPrint Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mGy2atYmCf23VOyZ4KKsxpiYfhE_WnzvHwNB8yQk5WtvFeFYpC0X37w2pmMaGOPhnxtuhMBKpSKC26TKekyjKceZ_h18rouv9sbG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：octoprint
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for the presence of a OctoPrint Installer Page.

## PoC

```yaml
id: octoprint-installer

info:
  name: OctoPrint Installation Page - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Checks for the presence of a OctoPrint Installer Page.
  classification:
    cpe: cpe:2.3:a:octoprint:octoprint:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: octoprint
    product: octoprint
    fofa-query: body="Thank you for installing OctoPrint"
  tags: install,octoprint,misconfig,intrusive,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Thank you for installing OctoPrint"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100b8b46c1635c3445b11a1a4f93d4487aab3b8ca0e8d4e4c3e315bd991ab14e782022001f43b7448bf0380d87a6c5782dccd4e9ee0bc8f219074f9ee975662594645bf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_octoprint-installer-octoprint-installation-page-exposure.yaml`](../../pocs/2025/2025_octoprint-installer-octoprint-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/octoprint-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/octoprint-installer.yaml
- https://mygit.osfipin.com/release/157148884
- https://octoprint.org/download/
- https://github.com/projectdiscovery/nuclei-templates
