---
title: 'wowonder-installer: WoWonder Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: wowonder
product: Wowonder installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/wowonder-installer.yaml
biupoc_url: https://poc.biu.life/ti/wBcnxeoP2vsgVMt5gkYV87f5dRWlpom-ADiaTzM0TbWERP8Lqo6gSlfniZPy-3ptOHlBVt5oqSbedjv3wzZNuUy7j0fB8ApqEQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/wowonder-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
---

# wowonder-installer: WoWonder Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wBcnxeoP2vsgVMt5gkYV87f5dRWlpom-ADiaTzM0TbWERP8Lqo6gSlfniZPy-3ptOHlBVt5oqSbedjv3wzZNuUy7j0fB8ApqEQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Wowonder installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed WoWonder installation page.

## PoC

```yaml
id: wowonder-installer

info:
  name: WoWonder Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed WoWonder installation page.
  reference:
    - https://www.wowonder.com/
  classification:
    cpe: cpe:2.3:a:wowonder:wowonder:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: wowonder
    product: wowonder
    fofa-query: body="WoWonder | Installation"
  tags: misconfig,install,exposure,wowonder,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "WoWonder | Installation"

      - type: status
        status:
          - 200
# digest: 490a00463044022023eaa4123ab3c15d2b168e1693914062bc6ffbbd0cc6b63873e9b0bb20fe68b5022048dde6cca60e52973b477848c4f4b270f98b804b94631f8194fd28bae726763c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wowonder-installer-wowonder-installation-page-exposure.yaml`](../../pocs/2025/2025_wowonder-installer-wowonder-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/wowonder-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/wowonder-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
