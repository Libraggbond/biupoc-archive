---
title: 'combodo-itop-installer: Combodo iTop Installer/Upgrade - Exposure'
cve: ''
severity: 高危
type: ''
vendor: combodo
product: Combodo iTop Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/combodo-itop-installer.yaml
biupoc_url: https://poc.biu.life/ti/sIcEazJxRicdgwagz40Zc4e54fMshiKNifM6y0NpQ7wHGEkp-fTRNGgeRFDi83BanajHN7dhxCmfuOJC8q8W16yXhBB-bTxAyS61-igJ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/itop-panel.yaml
- https://s4e.io/tools/combodo-itop-web-installer-scanner
- https://www.itophub.io/wiki/page?id=latest:install:start
- https://www.itophub.io/wiki/page?id=latest:install:upgrading_itop
- https://nvd.nist.gov/vuln/detail/CVE-2024-32870
- https://github.com/Combodo/iTop
- https://synacktiv.com/en/advisories/file-read-in-itop
- https://www.scribd.com/document/750003702/nykaa
---

# combodo-itop-installer: Combodo iTop Installer/Upgrade - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sIcEazJxRicdgwagz40Zc4e54fMshiKNifM6y0NpQ7wHGEkp-fTRNGgeRFDi83BanajHN7dhxCmfuOJC8q8W16yXhBB-bTxAyS61-igJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Combodo iTop Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Combodo iTop is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: combodo-itop-installer

info:
  name: Combodo iTop Installer/Upgrade - Exposure
  author: DhiyaneshDK
  severity: high
  description: Combodo iTop is susceptible to the Installation page exposure due to misconfiguration.
  reference:
    - https://www.itophub.io/wiki/page?id=2_4_0:install:install_wizard
  classification:
    cpe: cpe:2.3:a:combodo:itop:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: combodo
    product: itop
    shodan-query: html:"Installation" html:"itop"
  tags: misconfig,itop,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/setup/wizard.php'
      - '{{BaseURL}}/itop/setup/wizard.php'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "iTop Installation Wizard"
          - "/setup.js"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022012550911eb531d4bcfc8ad9121506d36d7297bc8cc4a3c7e291d5ef92fb2c8b2022100ced5f4208cb4de31a8c7a861f358cd1b9da8232abbdb361c29e881db2a412637:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_combodo-itop-installer-combodo-itop-installer-upgrade-exposure.yaml`](../../pocs/2025/2025_combodo-itop-installer-combodo-itop-installer-upgrade-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/combodo-itop-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/itop-panel.yaml
- https://s4e.io/tools/combodo-itop-web-installer-scanner
- https://www.itophub.io/wiki/page?id=latest:install:start
- https://www.itophub.io/wiki/page?id=latest:install:upgrading_itop
- https://nvd.nist.gov/vuln/detail/CVE-2024-32870
- https://github.com/Combodo/iTop
- https://synacktiv.com/en/advisories/file-read-in-itop
- https://www.scribd.com/document/750003702/nykaa
