---
title: 'adguard-installer: AdGuard - Installation'
cve: ''
severity: 高危
type: ''
vendor: adguard
product: adguard installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/adguard-installer.yaml
biupoc_url: https://poc.biu.life/ti/-Z_e2QBJV0a0lDy2wDeCpmswileVX0kmENH7_mLimIQRNIw60K-PM-ZVgYsV6N-ahnL8fu7I542WvA
references:
- https://adguard.com/en/download.html
- https://adguard.com/kb/adguard-for-android/installation/
- https://github.com/AdguardTeam/AdGuardHome
- https://adguard.com/en/adguard-home/overview.html
- https://adguard.com/kb/adguard-for-mac/installation/
- https://adguard.com/kb/adguard-for-windows/installation/
- https://github.com/adguardteam/adguardhome/wiki/Getting-Started
- https://adguard.com/kb/adguard-for-linux/installation/
- https://adguard.com/en/blog/introducing-new-adguard-installer.html
---

# adguard-installer: AdGuard - Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-Z_e2QBJV0a0lDy2wDeCpmswileVX0kmENH7_mLimIQRNIw60K-PM-ZVgYsV6N-ahnL8fu7I542WvA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：adguard installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

AdGuard Installation panel has been exposed.

## PoC

```yaml
id: adguard-installer

info:
  name: AdGuard - Installation
  author: ritikchaddha
  severity: high
  description: |
    AdGuard Installation panel has been exposed.
  classification:
    cpe: cpe:2.3:a:adguard:adguard:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: adguard
    product: adguard
    fofa-query: title="Setup AdGuard Home"
  tags: adguard,misconfig,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install.html"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Setup AdGuard Home'

      - type: status
        status:
          - 200
# digest: 490a0046304402200e158d67e11539967ea560f5899321b99a7ffd9673aeef5a28a492ef9be009bd02205391a056992c98ecc0937e835005e82c0732953f88caf6798c26437c7f48b95d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_adguard-installer-adguard-installation.yaml`](../../pocs/2025/2025_adguard-installer-adguard-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/adguard-installer.yaml
- https://adguard.com/en/download.html
- https://adguard.com/kb/adguard-for-android/installation/
- https://github.com/AdguardTeam/AdGuardHome
- https://adguard.com/en/adguard-home/overview.html
- https://adguard.com/kb/adguard-for-mac/installation/
- https://adguard.com/kb/adguard-for-windows/installation/
- https://github.com/adguardteam/adguardhome/wiki/Getting-Started
- https://adguard.com/kb/adguard-for-linux/installation/
- https://adguard.com/en/blog/introducing-new-adguard-installer.html
