---
title: 'permissions-installer: Permissions Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: suse
product: Permissions Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/permissions-installer.yaml
biupoc_url: https://poc.biu.life/ti/CIMYWouDh9k_BNJvlhUln6NcDU-MuW7gJXwZpPWYI4CfU-UxB8c4_2GoRNbsGmvpPHqGZRcZDV9OK1_u7g0
references:
- https://www.scribd.com/document/750003702/nykaa
- https://attack.mitre.org/techniques/T1574/005/
- https://cloud.google.com/blog/topics/threat-intelligence/privileges-third-party-windows-installers/
- https://blog.amberwolf.com/blog/2026/april/next-next-system/
- https://bherunda.medium.com/windows-privesc-detecting-alwaysinstallelevated-policy-abuse-f3ffa7a734bd
- https://opentip.kaspersky.com/landscape/techniques/T1574/005
- https://www.sentinelone.com/vulnerability-database/cve-2020-13884/
- https://www.connectwise.com/resources/windows-installer-elevation-of-privilege-vulnerability
---

# permissions-installer: Permissions Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CIMYWouDh9k_BNJvlhUln6NcDU-MuW7gJXwZpPWYI4CfU-UxB8c4_2GoRNbsGmvpPHqGZRcZDV9OK1_u7g0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Permissions Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Permissions Installer is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: permissions-installer

info:
  name: Permissions Installer Exposure
  author: pussycat0x
  severity: high
  description: Permissions Installer is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:suse:permissions:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: suse
    product: permissions
    shodan-query: title:" Permissions | Installer"
  tags: misconfig,permissions,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title> Permissions | Installer'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f303b0a08a8a4609b1cb1efd69bd98f52ef914f0eaed3d818673fae1e6d749eb022100dbd18dc3c53469982a701240f822917e94bf92c2fc387b5f8f4d120ea54bc24f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_permissions-installer-permissions-installer-exposure.yaml`](../../pocs/2025/2025_permissions-installer-permissions-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/permissions-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://attack.mitre.org/techniques/T1574/005/
- https://cloud.google.com/blog/topics/threat-intelligence/privileges-third-party-windows-installers/
- https://blog.amberwolf.com/blog/2026/april/next-next-system/
- https://bherunda.medium.com/windows-privesc-detecting-alwaysinstallelevated-policy-abuse-f3ffa7a734bd
- https://opentip.kaspersky.com/landscape/techniques/T1574/005
- https://www.sentinelone.com/vulnerability-database/cve-2020-13884/
- https://www.connectwise.com/resources/windows-installer-elevation-of-privilege-vulnerability
