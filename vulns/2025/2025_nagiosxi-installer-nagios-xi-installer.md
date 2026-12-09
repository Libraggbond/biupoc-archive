---
title: 'nagiosxi-installer: Nagios XI Installer'
cve: ''
severity: 高危
type: ''
vendor: nagios
product: nagiosxi-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/nagiosxi-installer.yaml
biupoc_url: https://poc.biu.life/ti/eAuKI5dww9hHdoNaD2VBrcvufns_Doi0DlUrfysYLYtUa_uMsgE6ejX3VET0RtAUOGfnnyQ
references:
- https://assets.nagios.com/downloads/nagiosxi/docs/Installing-Nagios-XI-Manually-on-Linux.pdf
- https://assets.nagios.com/downloads/nagiosxi/xi-latest.tar.gz
- https://www.nagios.org/downloads/
- https://assets.nagios.com/downloads/nagiosxi/docs/Manual-Install-Instructions-for-Nagios-XI-2026.pdf
- https://assets.nagios.com/downloads/nagiosxi/docs/installation-manual-of-Nagios-XI-2024.pdf
- https://www.nagios.com/products/nagios-xi
- https://support.nagios.com/forum/
- https://github.com/NagiosEnterprises
- https://assets.nagios.com/downloads/nagiosxi/install.sh
- https://www.tecmint.com/install-nagios-xi-on-ubuntu/
---

# nagiosxi-installer: Nagios XI Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eAuKI5dww9hHdoNaD2VBrcvufns_Doi0DlUrfysYLYtUa_uMsgE6ejX3VET0RtAUOGfnnyQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：nagiosxi-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Nagios XI is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: nagiosxi-installer

info:
  name: Nagios XI Installer
  author: ritikchaddha
  severity: high
  description: Nagios XI is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:nagios:nagios_xi:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: nagios
    product: nagios_xi
    shodan-query: title:"Nagios XI"
  tags: misconfig,exposure,install,nagiosxi,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/nagiosxi/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Nagios XI Installation'

      - type: status
        status:
          - 200
# digest: 4a0a004730450220671e9f650aa22f0f6ccc67045f3d9ef3ba39e8d6c0f424e74d64bd982afb86c0022100c12bd0d1ab760fa77c876718b064345e852adff8edfa9b83a3fd5a3d7d647261:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nagiosxi-installer-nagios-xi-installer.yaml`](../../pocs/2025/2025_nagiosxi-installer-nagios-xi-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/nagiosxi-installer.yaml
- https://assets.nagios.com/downloads/nagiosxi/docs/Installing-Nagios-XI-Manually-on-Linux.pdf
- https://assets.nagios.com/downloads/nagiosxi/xi-latest.tar.gz
- https://www.nagios.org/downloads/
- https://assets.nagios.com/downloads/nagiosxi/docs/Manual-Install-Instructions-for-Nagios-XI-2026.pdf
- https://assets.nagios.com/downloads/nagiosxi/docs/installation-manual-of-Nagios-XI-2024.pdf
- https://www.nagios.com/products/nagios-xi
- https://support.nagios.com/forum/
- https://github.com/NagiosEnterprises
- https://assets.nagios.com/downloads/nagiosxi/install.sh
- https://www.tecmint.com/install-nagios-xi-on-ubuntu/
