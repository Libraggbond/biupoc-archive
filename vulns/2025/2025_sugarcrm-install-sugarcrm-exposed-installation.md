---
title: 'sugarcrm-install: SugarCRM Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: sugarcrm
product: SugarCRM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/sugarcrm-install.yaml
biupoc_url: https://poc.biu.life/ti/pxDIAGE95s1XINMyQBGEvKxvsaHmA32CoBcCDjqXuTrqqRZl3cEHBmnfSS7anlMbxkpdothEnkZ-9mU8PjNdUA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/sugarcrm-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/128888642
- https://support.sugarcrm.com/knowledge_base/installation_upgrade/
- https://support.sugarcrm.com/documentation/sugar_versions/14.0/ent/installation_and_upgrade_guide/
---

# sugarcrm-install: SugarCRM Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pxDIAGE95s1XINMyQBGEvKxvsaHmA32CoBcCDjqXuTrqqRZl3cEHBmnfSS7anlMbxkpdothEnkZ-9mU8PjNdUA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SugarCRM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SugarCRM is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: sugarcrm-install

info:
  name: SugarCRM Exposed Installation
  author: ritikchaddha
  severity: high
  description: SugarCRM is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:sugarcrm:sugarcrm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: sugarcrm
    product: sugarcrm
    shodan-query: title:"Sugar Setup Wizard"
  tags: misconfig,sugar,sugarcrm,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Sugar Setup Wizard"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502202d7056f691a08f348257863d1fa9f136e5d51485ed8f779d759e54725d42eb2c022100d7063d1fad38ade2de7171f6d323fa6423e887bf1e0f3d7445fe0de5bf550760:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sugarcrm-install-sugarcrm-exposed-installation.yaml`](../../pocs/2025/2025_sugarcrm-install-sugarcrm-exposed-installation.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/sugarcrm-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/128888642
- https://support.sugarcrm.com/knowledge_base/installation_upgrade/
- https://support.sugarcrm.com/documentation/sugar_versions/14.0/ent/installation_and_upgrade_guide/
