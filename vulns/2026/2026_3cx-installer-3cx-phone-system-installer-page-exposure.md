---
title: '3cx-installer: 3CX Phone System - Installer Page Exposure'
cve: ''
severity: 高危
type: ''
vendor: 3cx
product: 3CX Phone System
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/3cx-installer.yaml
biupoc_url: https://poc.biu.life/ti/PuHJvcJmiAkE91YkbeEutUFk1ZMuRHkQoj4C-B4HOHcr_rrHH6-OniTHBcxU5xWv90oPxnRvO1CkLflTyI7fm95sXA3ZwNKvJq-_
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/3cx-installer.yaml
- https://pentest-tools.com/vulnerabilities-exploits/3cx-phone-system-installer-page-exposure_29123
- https://s4e.io/tools/3cx-phone-system-installer-page-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/24026274911
- https://cve.imfht.com/poc_detail/175a3535ab953adacc99216c94c5dcef0e5e5cab?lang=en
---

# 3cx-installer: 3CX Phone System - Installer Page Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PuHJvcJmiAkE91YkbeEutUFk1ZMuRHkQoj4C-B4HOHcr_rrHH6-OniTHBcxU5xWv90oPxnRvO1CkLflTyI7fm95sXA3ZwNKvJq-_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：3CX Phone System
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

A 3CX Phone System installer or setup wizard page is publicly accessible. This web-based configuration tool is used for initial PBX setup including admin credential creation, SIP trunk configuration, license activation, and network settings. Exposure of this page allows unauthenticated attackers to reconfigure or take over the phone system.

## PoC

```yaml
id: 3cx-installer

info:
  name: 3CX Phone System - Installer Page Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    A 3CX Phone System installer or setup wizard page is publicly accessible. This web-based configuration tool is used for initial PBX setup including admin credential creation, SIP trunk configuration, license activation, and network settings. Exposure of this page allows unauthenticated attackers to reconfigure or take over the phone system.
  impact: |
    An attacker can access the setup wizard to create admin credentials, modify SIP trunk settings, or take complete control of the PBX without authentication.
  remediation: |
    Restrict access to the 3CX installer and configuration pages to trusted internal networks only. Ensure the setup wizard port (5015) and management console are not exposed to the internet.
  reference:
    - https://www.3cx.com/docs/manual/install/
    - https://www.3cx.com/
  classification:
    cwe-id: CWE-668
  metadata:
    verified: true
    max-request: 1
    vendor: 3cx
    product: 3cx
    shodan-query: http.title:"3CX Phone System Management Console"
    fofa-query: title="3CX Phone System Management Console"
  tags: 3cx,voip,exposure,misconfig,installer,panel

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "3CX Configuration Tool"
          - "3CX Initial Setup"
          - "Welcome to the 3CX Management Console"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a0047304502200fcb8d407e74cc610627578786b8ecc78a515688701f2d8cad7e884930fc472a022100c26442dff19a8a77fa8077dfe11f3e936cacd2f8df9bf6382f415ccba75ed020:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_3cx-installer-3cx-phone-system-installer-page-exposure.yaml`](../../pocs/2026/2026_3cx-installer-3cx-phone-system-installer-page-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/3cx-installer.yaml
- https://pentest-tools.com/vulnerabilities-exploits/3cx-phone-system-installer-page-exposure_29123
- https://s4e.io/tools/3cx-phone-system-installer-page-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/24026274911
- https://cve.imfht.com/poc_detail/175a3535ab953adacc99216c94c5dcef0e5e5cab?lang=en
