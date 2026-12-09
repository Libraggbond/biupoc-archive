---
title: 'sftpgo-admin-setup: SFTPGo Admin - Setup'
cve: ''
severity: 高危
type: ''
vendor: sftpgo_project
product: SFTPGo Admin Setup
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sftpgo-admin-setup.yaml
biupoc_url: https://poc.biu.life/ti/Y5hwKZ4hD3wxUBwGMdbVmUg3jAkJLoNMYjoPD-5FcKjNUqJnoSe_6bl1RQkATj3TACHd-pMITgJPfAY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sftpgo-admin-setup.yaml
- https://s4e.io/tools/sftpgo-admin-installation-page-exposure-scanner
- https://pentest-tools.com/vulnerabilities-exploits/sftpgo-admin-setup_28976
- https://docs.sftpgo.com/2.6/initial-configuration/
- https://github.com/drakkan/sftpgo/discussions/1516
- https://stackoverflow.com/questions/77311499/creating-first-admin-in-sftpgo-using-vm-instance-startup-script
- https://registry.terraform.io/providers/drakkan/sftpgo/latest/docs/resources/admin
---

# sftpgo-admin-setup: SFTPGo Admin - Setup

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y5hwKZ4hD3wxUBwGMdbVmUg3jAkJLoNMYjoPD-5FcKjNUqJnoSe_6bl1RQkATj3TACHd-pMITgJPfAY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SFTPGo Admin Setup
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SFTPGo Admin Password setup page has been exposed.

## PoC

```yaml
id: sftpgo-admin-setup

info:
  name: SFTPGo Admin - Setup
  author: ritikchaddha
  severity: high
  description: |
    SFTPGo Admin Password setup page has been exposed.
  classification:
    cpe: cpe:2.3:a:sftpgo_project:sftpgo:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: sftpgo_project
    product: sftpgo
    fofa-query: title="SFTPGo - Setup"
  tags: sftpgo,misconfig,setup,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/web/admin/setup"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'SFTPGo - Setup'
          - 'SFTPGo you need to create an admin user'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009aa5d6be5810bf5034cf8234da32241ef9aa1ed50e9efe125661c32ee7d53737022061e627ab299eebd5d29823e11e811604abd306db796d5b53f8f93bd3a81af370:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sftpgo-admin-setup-sftpgo-admin-setup.yaml`](../../pocs/2025/2025_sftpgo-admin-setup-sftpgo-admin-setup.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sftpgo-admin-setup.yaml
- https://s4e.io/tools/sftpgo-admin-installation-page-exposure-scanner
- https://pentest-tools.com/vulnerabilities-exploits/sftpgo-admin-setup_28976
- https://docs.sftpgo.com/2.6/initial-configuration/
- https://github.com/drakkan/sftpgo/discussions/1516
- https://stackoverflow.com/questions/77311499/creating-first-admin-in-sftpgo-using-vm-instance-startup-script
- https://registry.terraform.io/providers/drakkan/sftpgo/latest/docs/resources/admin
