---
title: 'forgejo-installer: Forgejo Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: forgejo-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/forgejo-installer.yaml
biupoc_url: https://poc.biu.life/ti/TbZ59RIpiTzv0PfQ7N6Jc_gf-Ay1Uj7MIPTQ_GJq9tMciXChUnGVJVG7LpmG9hNP9eQTS-Z77hwCbl4Gr3dCCsQ-aEwzEA
references:
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://forgejo.org/docs/next/admin/installation/
- https://forgejo.org/docs/next/admin/installation/binary/
- https://forgejo.org/docs/next/admin/installation/docker/
- https://projectdiscovery.io/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/forgejo-repositories-exposure-scanner
---

# forgejo-installer: Forgejo Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TbZ59RIpiTzv0PfQ7N6Jc_gf-Ay1Uj7MIPTQ_GJq9tMciXChUnGVJVG7LpmG9hNP9eQTS-Z77hwCbl4Gr3dCCsQ-aEwzEA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：forgejo-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for the presence of a Forgejo Installer Page.

## PoC

```yaml
id: forgejo-installer

info:
  name: Forgejo Installation Page - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Checks for the presence of a Forgejo Installer Page.
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="Installation - Forgejo:"
  tags: install,Forgejo,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Installation - Forgejo: Beyond coding. We Forge.</title>"

      - type: status
        status:
          - 200
# digest: 4a0a004730450220385250d6f28effbc1da69214f072925598c3522756aa7e9e1524883be254ee21022100d06d9e4b8f6948337b3cb52eac5ce9d4084d1a0854ac5b8af8fb9a9c4f64d195:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_forgejo-installer-forgejo-installation-page-exposure.yaml`](../../pocs/2025/2025_forgejo-installer-forgejo-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/forgejo-installer.yaml
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://forgejo.org/docs/next/admin/installation/
- https://forgejo.org/docs/next/admin/installation/binary/
- https://forgejo.org/docs/next/admin/installation/docker/
- https://projectdiscovery.io/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/forgejo-repositories-exposure-scanner
