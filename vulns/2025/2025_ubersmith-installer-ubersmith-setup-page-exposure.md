---
title: 'ubersmith-installer: Ubersmith Setup Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Ubersmith
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ubersmith-installer.yaml
biupoc_url: https://poc.biu.life/ti/c8ySu_t_HkACyLItVa7l5RbqnWwASuifRa8HR6NXacfUC9qFosx_dYuHH8DuC6m4QmrRJnoR4quBD6S5S6LCmRn6pmckjw
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/TeamUbersmith/ubersmith_installer
- https://docs.ubersmith.com/article.php?id=231
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/install/ubersmith-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
---

# ubersmith-installer: Ubersmith Setup Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c8ySu_t_HkACyLItVa7l5RbqnWwASuifRa8HR6NXacfUC9qFosx_dYuHH8DuC6m4QmrRJnoR4quBD6S5S6LCmRn6pmckjw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Ubersmith
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Ubersmith Setup page.

## PoC

```yaml
id: ubersmith-installer

info:
  name: Ubersmith Setup Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed Ubersmith Setup page.
  reference:
    - https://ubersmith.com/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Ubersmith Setup"
  tags: misconfig,install,exposure,ubersmith,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup/index.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Ubersmith Setup"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100942c4fa5b1a36f7902adb8859b6e1072d1f1eb5ddf8785fa178c0e7521a19fc0022072c103c8b45a3fb68644d16fb001dd523c1ed5b7c3c4343b71a11135662c6afe:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ubersmith-installer-ubersmith-setup-page-exposure.yaml`](../../pocs/2025/2025_ubersmith-installer-ubersmith-setup-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ubersmith-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/TeamUbersmith/ubersmith_installer
- https://docs.ubersmith.com/article.php?id=231
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/install/ubersmith-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
