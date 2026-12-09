---
title: 'azuracast-installer: AzuraCast - Unfinished Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: AzuraCast
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/azuracast-installer.yaml
biupoc_url: https://poc.biu.life/ti/otmj5lo9bzUTeeZyAb3jNK4rzm_Xugt0Vs-_pSwYTKC0irFVur_JSkGI53sqaqnSrxSo-oXAvvtoY7F16ExZotE1h7GLOcsS
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/azuracast-installer.yaml
- https://www.azuracast.com/docs/getting-started/installation/
- https://github.com/AzuraCast/AzuraCast
- https://www.azuracast.com/docs/getting-started/installation/docker/
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23823766301
---

# azuracast-installer: AzuraCast - Unfinished Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/otmj5lo9bzUTeeZyAb3jNK4rzm_Xugt0Vs-_pSwYTKC0irFVur_JSkGI53sqaqnSrxSo-oXAvvtoY7F16ExZotE1h7GLOcsS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：AzuraCast
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

Detected exposed AzuraCast setup wizard that allows unauthorized superuser account creation.An unfinished AzuraCast installation exposes setup endpoints that enable attackers to createadministrator accounts and gain full control of the application.

## PoC

```yaml
id: azuracast-installer

info:
  name: AzuraCast - Unfinished Installation
  author: DhiyaneshDk
  severity: high
  description: |
    Detected exposed AzuraCast setup wizard that allows unauthorized superuser account creation.An unfinished AzuraCast installation exposes setup endpoints that enable attackers to create
    administrator accounts and gain full control of the application.
  reference:
    - https://github.com/AzuraCast/AzuraCast
    - https://docs.azuracast.com/en/getting-started/installation
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Set Up AzuraCast"
  tags: misconfig,azuracast,exposure,unauth

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup/register"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Set Up AzuraCast"
          - "SetupRegister"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fb7b808c1937d346b8cd835c075a37f5080fd29313411979f56daf5e50b26c14022031ce73725abd59d31ead26cf4e43ce0d1e39b7961ab5d61bb71e7462a779dca4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_azuracast-installer-azuracast-unfinished-installation.yaml`](../../pocs/2026/2026_azuracast-installer-azuracast-unfinished-installation.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/azuracast-installer.yaml
- https://www.azuracast.com/docs/getting-started/installation/
- https://github.com/AzuraCast/AzuraCast
- https://www.azuracast.com/docs/getting-started/installation/docker/
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23823766301
