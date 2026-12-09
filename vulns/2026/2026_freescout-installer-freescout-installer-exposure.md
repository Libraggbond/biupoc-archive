---
title: 'freescout-installer: FreeScout Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: freescout
product: FreeScout
published: '2026-04-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/freescout-installer.yaml
biupoc_url: https://poc.biu.life/ti/SNrNcy5hDURbRQRjmx8-4FrzUiKn9cMj2hHmJZ5zKgoGeviaIIJygbxjCPxaC_xJ_yZ2GsfCcsEy9RME-03G
references:
- https://cloud.projectdiscovery.io/?template=freescout-installer
- https://s4e.io/tools/freescout-installer-exposure-5548
- https://s4e.io/tools/freescout-installer-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/freescout-installer-exposure_29179
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-r4COr59W
- https://github.com/projectdiscovery/nuclei-templates/pull/15888
- https://freescout.net/
- https://github.com/freescout-help-desk/freescout/wiki/Installation-Guide
- https://www.ox.security/blog/freescout-rce-cve-2026-27636/
---

# freescout-installer: FreeScout Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SNrNcy5hDURbRQRjmx8-4FrzUiKn9cMj2hHmJZ5zKgoGeviaIIJygbxjCPxaC_xJ_yZ2GsfCcsEy9RME-03G) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：FreeScout
- **收录日期**：2026-04-16
- **PoC 状态**：Public

## 描述

FreeScout is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: freescout-installer

info:
  name: FreeScout Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    FreeScout is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:freescout:freescout:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: freescout
    product: freescout
    shodan-query: http.title:"FreeScout Installer"
  tags: misconfig,exposure,install,freescout,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "FreeScout Installer"
          - "Easy Installation and Setup Wizard"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a64fa8b8b0657dd5fc8100a313004d5e871da3f98d12c6bfcf59278ca811050b022010f48d59f6cad60748a2bc450fddec80155af67e3a3e929a25600112581a685f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_freescout-installer-freescout-installer-exposure.yaml`](../../pocs/2026/2026_freescout-installer-freescout-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/freescout-installer.yaml
- https://cloud.projectdiscovery.io/?template=freescout-installer
- https://s4e.io/tools/freescout-installer-exposure-5548
- https://s4e.io/tools/freescout-installer-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/freescout-installer-exposure_29179
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-r4COr59W
- https://github.com/projectdiscovery/nuclei-templates/pull/15888
- https://freescout.net/
- https://github.com/freescout-help-desk/freescout/wiki/Installation-Guide
- https://www.ox.security/blog/freescout-rce-cve-2026-27636/
