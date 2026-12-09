---
title: 'subrion-installer: Subrion CMS Web Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: intelliants
product: Subrion CMS Web Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/subrion-installer.yaml
biupoc_url: https://poc.biu.life/ti/WnTYvg1cKbqMUCL-hpm94r_GRmMA01AibP2GbqMaXeh82wSniMyuiMVAXP6-PaTkAZCf9fApIpo3XEj9dZXUcBbRh5E
references:
- https://github.com/intelliants/subrion-installer
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/subrion-installer.yaml
- https://subrion.org/
- https://www.exploit-db.com/exploits/49876
- https://nvd.nist.gov/vuln/detail/CVE-2025-70958
- https://medium.com/@nyambiblaise/walkthrough-subrion-cms-web-shell-upload-to-cron-based-privilege-escalation-cve-2021-2220-7f195494aebc
---

# subrion-installer: Subrion CMS Web Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WnTYvg1cKbqMUCL-hpm94r_GRmMA01AibP2GbqMaXeh82wSniMyuiMVAXP6-PaTkAZCf9fApIpo3XEj9dZXUcBbRh5E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Subrion CMS Web Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Subrion CMS Web Installer has been exposed.

## PoC

```yaml
id: subrion-installer

info:
  name: Subrion CMS Web Installer - Exposure
  author: ritikchaddha
  severity: high
  description: |
    Subrion CMS Web Installer has been exposed.
  reference:
    - https://github.com/intelliants/subrion
  classification:
    cpe: cpe:2.3:a:intelliants:subrion:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: intelliants
    product: subrion
    fofa-query: title="Subrion CMS Web Installer"
  tags: subrion,cms,install,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Subrion CMS Web Installer"
          - "Installation wizard"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402207add11ca53d010b258382b7fbe703f43cfe44590e93838422db316786daa34c4022055a0c9863365d191824a98b8a53e9c1ea08c74a5934ab56f8b534c7a95d71db3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_subrion-installer-subrion-cms-web-installer-exposure.yaml`](../../pocs/2025/2025_subrion-installer-subrion-cms-web-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/subrion-installer.yaml
- https://github.com/intelliants/subrion-installer
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/subrion-installer.yaml
- https://subrion.org/
- https://www.exploit-db.com/exploits/49876
- https://nvd.nist.gov/vuln/detail/CVE-2025-70958
- https://medium.com/@nyambiblaise/walkthrough-subrion-cms-web-shell-upload-to-cron-based-privilege-escalation-cve-2021-2220-7f195494aebc
