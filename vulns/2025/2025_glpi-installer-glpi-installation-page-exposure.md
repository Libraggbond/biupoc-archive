---
title: 'glpi-installer: GLPI Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: glpi-project
product: glpi-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/glpi-installer.yaml
biupoc_url: https://poc.biu.life/ti/Rg-VxpdDgt06aAeRr4jSsmqkM5CqhROTgSDGA7lwr1D-hzmpVyOTc3qSdBaTiaYH1IQDHOrS8R7KU85cG2JA3LMFjIg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/glpi-panel.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://glpi-install.readthedocs.io/
- https://forum.glpi-project.org/
---

# glpi-installer: GLPI Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rg-VxpdDgt06aAeRr4jSsmqkM5CqhROTgSDGA7lwr1D-hzmpVyOTc3qSdBaTiaYH1IQDHOrS8R7KU85cG2JA3LMFjIg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：glpi-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed GLPI Setup page.

## PoC

```yaml
id: glpi-installer

info:
  name: GLPI Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed GLPI Setup page.
  reference:
    - https://glpi-project.org/
  classification:
    cpe: cpe:2.3:a:glpi-project:glpi:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: glpi-project
    product: glpi
    shodan-query: html:"Setup GLPI"
  tags: misconfig,install,exposure,glpi,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/install.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Setup GLPI"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022079984e5ab08cd1a78c9210a78f6b69acd84208a155c35e8a71b256677f128c2302210082bde2987de32d3ce7403f95a90776ee1437fbe4e27df182c6fd7d502200260a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_glpi-installer-glpi-installation-page-exposure.yaml`](../../pocs/2025/2025_glpi-installer-glpi-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/glpi-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/glpi-panel.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://glpi-install.readthedocs.io/
- https://forum.glpi-project.org/
