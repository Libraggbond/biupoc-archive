---
title: 'pandora-fms-installer: Pandora FMS Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: pandorafms
product: pandora-fms-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/pandora-fms-installer.yaml
biupoc_url: https://poc.biu.life/ti/o0Bi0ADqSCQRLmDNPXgNyJPL1Tpc_Abztyl8nwsYYqlTerEz2Ituoc4pJ72R2ETF7S1ddXSYF9t3XwgqCH3iob0GjJlcN7jNlNbbuY8
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/pandora-fms-console.yaml
---

# pandora-fms-installer: Pandora FMS Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o0Bi0ADqSCQRLmDNPXgNyJPL1Tpc_Abztyl8nwsYYqlTerEz2Ituoc4pJ72R2ETF7S1ddXSYF9t3XwgqCH3iob0GjJlcN7jNlNbbuY8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：pandora-fms-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Pandora FMS installation page.

## PoC

```yaml
id: pandora-fms-installer

info:
  name: Pandora FMS Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed Pandora FMS installation page.
  reference:
    - https://pandorafms.com/en/
  classification:
    cpe: cpe:2.3:a:pandorafms:pandora_fms:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: pandorafms
    product: pandora_fms
    fofa-query: body="Pandora FMS - Installation Wizard"
  tags: misconfig,install,exposure,pandora-fms,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Pandora FMS - Installation Wizard"

      - type: status
        status:
          - 200
# digest: 490a004630440220684fdd0b8c5200392f7640fe49a50c1fa63c96ec50d756d6439aab100714323d022079229d8dcb77441bd1e14cbe77961bc462b5141c227b8f3c61525cd5bd90d01c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pandora-fms-installer-pandora-fms-installation-page-exposure.yaml`](../../pocs/2025/2025_pandora-fms-installer-pandora-fms-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/pandora-fms-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/pandora-fms-console.yaml
