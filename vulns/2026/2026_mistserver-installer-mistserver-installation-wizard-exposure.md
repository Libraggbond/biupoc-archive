---
title: 'mistserver-installer: MistServer Installation Wizard - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ddvtech
product: MistServer Installer
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mistserver-installer.yaml
biupoc_url: https://poc.biu.life/ti/3sAmjoWrDxhiQyDdUQoPRwSne3XJ_fTpcwozd7HSXLMhVyfkiJVUSE6DNoEXKn48qs2iIldsgyOBhdfojtcv2oNMYEQ5h2YhuUTSO1q2
references:
- https://pentest-tools.com/vulnerabilities-exploits/mistserver-installation-wizard-exposure_29064
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/installer/mistserver-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23488802771
- https://s4e.io/tools/mistserver-installation-wizard-exposure-detection-scanner
- https://docs.mistserver.org/mistserver/quickstart/installation/
- https://mistserver.org/download
- https://github.com/projectdiscovery/nuclei-templates/pull/15674
---

# mistserver-installer: MistServer Installation Wizard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3sAmjoWrDxhiQyDdUQoPRwSne3XJ_fTpcwozd7HSXLMhVyfkiJVUSE6DNoEXKn48qs2iIldsgyOBhdfojtcv2oNMYEQ5h2YhuUTSO1q2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：MistServer Installer
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

MistServer installation/setup wizard is publicly accessible, allowing unauthorized users to create admin accounts and take full control of the streaming server. This is a first-user-wins vulnerability.

## PoC

```yaml
id: mistserver-installer

info:
  name: MistServer Installation Wizard - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    MistServer installation/setup wizard is publicly accessible, allowing unauthorized users to create admin accounts and take full control of the streaming server. This is a first-user-wins vulnerability.
  reference:
    - https://docs.mistserver.org/mistserver/configuration
    - https://mistserver.org/
  impact: |
    An attacker can create an admin account on unconfigured MistServer instances,
    gaining full control over the streaming server configuration and content.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"MistServer"
    fofa-query: title="MistServer"
    product: mistserver
    vendor: ddvtech
  tags: misconfig,mistserver,install,exposure

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "MistServer"
          - "Management Interface"
        condition: and

      - type: word
        part: body
        words:
          - "Create new account"
          - "No account has been created yet"
          - "Select other host"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d5ab68393fd87d13255f0be1fef51cc689d17e942562e3c55ac66d8e7101cc5f02203124b201fc9386ec4907da77fea9300e5c79350012e71bc221b3e01db9fcf741:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_mistserver-installer-mistserver-installation-wizard-exposure.yaml`](../../pocs/2026/2026_mistserver-installer-mistserver-installation-wizard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mistserver-installer.yaml
- https://pentest-tools.com/vulnerabilities-exploits/mistserver-installation-wizard-exposure_29064
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/installer/mistserver-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23488802771
- https://s4e.io/tools/mistserver-installation-wizard-exposure-detection-scanner
- https://docs.mistserver.org/mistserver/quickstart/installation/
- https://mistserver.org/download
- https://github.com/projectdiscovery/nuclei-templates/pull/15674
