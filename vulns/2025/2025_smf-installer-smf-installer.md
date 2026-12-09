---
title: 'smf-installer: SMF Installer'
cve: ''
severity: 高危
type: ''
vendor: simplemachines
product: SMF Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/smf-installer.yaml
biupoc_url: https://poc.biu.life/ti/r9VTauXVMR0rbHGh9whRkGgt2CSb6XCq-NJQ-s6QIpL--gxZLVN0zspY168i
references:
- https://www.nexusmods.com/hitman3/mods/200
- https://github.com/atampy25/simple-mod-framework
- https://github.com/atampy25/simple-mod-framework/releases
- https://www.hitmanforum.com/t/simple-mod-framework/13031
- https://www.nexusmods.com/hitman3/mods/200?tab=files
---

# smf-installer: SMF Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r9VTauXVMR0rbHGh9whRkGgt2CSb6XCq-NJQ-s6QIpL--gxZLVN0zspY168i) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SMF Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SMF is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: smf-installer

info:
  name: SMF Installer
  author: DhiyaneshDk
  severity: high
  description: SMF is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:simplemachines:simple_machine_forum:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: simplemachines
    product: simple_machine_forum
    shodan-query: title:"SMF Installer"
  tags: misconfig,smf,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'SMF Installer'
          - 'Progress'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 490a00463044022064da4205cf81e540f0c9f4d86857a68ef0bb7e53f68bfab0b92f8e6d552df10702201aaf4a257e7dca736d5da78d13a7a2b79f6ce3afdb902191e67efe4bab39100c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smf-installer-smf-installer.yaml`](../../pocs/2025/2025_smf-installer-smf-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/smf-installer.yaml
- https://www.nexusmods.com/hitman3/mods/200
- https://github.com/atampy25/simple-mod-framework
- https://github.com/atampy25/simple-mod-framework/releases
- https://www.hitmanforum.com/t/simple-mod-framework/13031
- https://www.nexusmods.com/hitman3/mods/200?tab=files
