---
title: 'froxlor-installer: Froxlor Server Management - Installer'
cve: ''
severity: 高危
type: ''
vendor: froxlor
product: froxlor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/froxlor-installer.yaml
biupoc_url: https://poc.biu.life/ti/njlU7SrS2LSga1O1V0zCVI4ASlzklo7p08r4S_X_aQ05VXWqshlaedkKiMrs70ISke68Y2oAhb-0xREql2Ji2w5f_ofxrA
references:
- https://docs.froxlor.org/latest/general/installation/
- https://froxlor.org/download
- https://www.froxlor.org/
- https://github.com/Hosting-MP/froxlor-installer
- https://docs.froxlor.org/latest/general/installation/apt-package.html
- https://www.atlantic.net/dedicated-server-hosting/how-to-install-froxlor-server-management-panel-on-ubuntu-22-04/
- https://computingforgeeks.com/install-froxlor-server-management-panel-on-ubuntu-debian/
- https://www.ramnode.com/guides/froxlor
- https://forum.froxlor.org/index.php?/topic/20241-cant-access-the-froxlor-server-management-panel-after-installation/
- https://www.youtube.com/watch?v=taX-BR9_Wdg
---

# froxlor-installer: Froxlor Server Management - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/njlU7SrS2LSga1O1V0zCVI4ASlzklo7p08r4S_X_aQ05VXWqshlaedkKiMrs70ISke68Y2oAhb-0xREql2Ji2w5f_ofxrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：froxlor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the Froxlor Server Management Panel installation page.

## PoC

```yaml
id: froxlor-installer

info:
  name: Froxlor Server Management - Installer
  author: DhiyaneshDK
  severity: high
  description: |
    Detects the Froxlor Server Management Panel installation page.
  reference:
    - https://www.exploit-db.com/ghdb/8397
  classification:
    cpe: cpe:2.3:a:froxlor:froxlor:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: froxlor
    product: froxlor
    fofa-query: title="Froxlor Server Management Panel - Installation"
  tags: misconfig,froxlor,installer,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/install.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Froxlor Server Management Panel - Installation"

      - type: status
        status:
          - 200
# digest: 490a004630440220696b8ad5f97de8a2b03214942df97dc31df1cc2f2b16232cc841a543dd397c5c02200a8fe44282597e1d9051485f16210b3c0cae5da2eafd6abb2d6e761986270d9c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_froxlor-installer-froxlor-server-management-installer.yaml`](../../pocs/2025/2025_froxlor-installer-froxlor-server-management-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/froxlor-installer.yaml
- https://docs.froxlor.org/latest/general/installation/
- https://froxlor.org/download
- https://www.froxlor.org/
- https://github.com/Hosting-MP/froxlor-installer
- https://docs.froxlor.org/latest/general/installation/apt-package.html
- https://www.atlantic.net/dedicated-server-hosting/how-to-install-froxlor-server-management-panel-on-ubuntu-22-04/
- https://computingforgeeks.com/install-froxlor-server-management-panel-on-ubuntu-debian/
- https://www.ramnode.com/guides/froxlor
- https://forum.froxlor.org/index.php?/topic/20241-cant-access-the-froxlor-server-management-panel-after-installation/
- https://www.youtube.com/watch?v=taX-BR9_Wdg
