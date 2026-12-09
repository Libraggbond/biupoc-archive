---
title: 'strapi-admin-installer: Strapi Admin - Installer'
cve: ''
severity: 高危
type: ''
vendor: ''
product: strapi-admin-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/strapi-admin-installer.yaml
biupoc_url: https://poc.biu.life/ti/Z5i69Y3dpTVgxLLcPigRlMUjqjJ8Qkqpvtr04HANVp_3xRs1xtrUSMqXsEJa4jDKYZKuIaFc0Eb2l_uJ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/strapi-admin-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# strapi-admin-installer: Strapi Admin - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z5i69Y3dpTVgxLLcPigRlMUjqjJ8Qkqpvtr04HANVp_3xRs1xtrUSMqXsEJa4jDKYZKuIaFc0Eb2l_uJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：strapi-admin-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Strapi Admin Registration enabled was detected.

## PoC

```yaml
id: strapi-admin-installer

info:
  name: Strapi Admin - Installer
  author: dhiyaneshDk
  severity: critical
  description: |
    Strapi Admin Registration enabled was detected.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Welcome to your Strapi app" html:"create an administrator"
  tags: misconfig,exposure,strapi,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Welcome to your Strapi app"
          - "Click to create the first administration"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220297f982ede460fcec6d779699d8317ce8512097144df64daa86f1d2dec729e6802210096a7ff9b6c41b5f17d1408a1a0b4c51dbd367bd090d8cb0ebbfaba3b3427a7ed:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_strapi-admin-installer-strapi-admin-installer.yaml`](../../pocs/2025/2025_strapi-admin-installer-strapi-admin-installer.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/strapi-admin-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
