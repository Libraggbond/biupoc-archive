---
title: 'testrail-install: TestRail Installation Wizard'
cve: ''
severity: 高危
type: ''
vendor: gurock
product: testrail-install
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/testrail-install.yaml
biupoc_url: https://poc.biu.life/ti/rNjrsTjluiWrVK6GFbVI-CR06BWp0tg1ClxtQ7GmUtdASKT2jR1A_e03DRbv5JpEHeFH7nkpTSPASPbFQ6qU
references:
- https://support.testrail.com/hc/en-us/articles/7420786485908-Installing-TestRail
- https://support.testrail.com/hc/en-us/articles/7239821532820-Installing-TestRail
- https://support.testrail.com/hc/en-us/articles/43424239958036-Installing-TestRail-Windows
- https://support.testrail.com/hc/en-us/articles/13095111180052-Installing-TestRail-Unix-Linux-8-0-1-1029-version
- https://support.testrail.com/hc/en-us/articles/7235586557460-Installation-requirements
- https://support.testrail.com/hc/en-us/articles/35983967944852-Installing-TestRail-Windows-9-0-0-1091-version
---

# testrail-install: TestRail Installation Wizard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rNjrsTjluiWrVK6GFbVI-CR06BWp0tg1ClxtQ7GmUtdASKT2jR1A_e03DRbv5JpEHeFH7nkpTSPASPbFQ6qU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：testrail-install
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

TestRail is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: testrail-install

info:
  name: TestRail Installation Wizard
  author: DhiyaneshDk
  severity: high
  description: TestRail is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:gurock:testrail:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: gurock
    product: testrail
    shodan-query: title:"TestRail Installation Wizard"
  tags: misconfig,testrail,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/index.php?/installer"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "TestRail Installation Wizard"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022008e557a68221174dcd5790fac9150f954bc4b357f8783d3e563522482dd74d61022100a69284b923f05c1e34daec2f6057647702de7fa4cb2f96224bc6dac23e143280:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_testrail-install-testrail-installation-wizard.yaml`](../../pocs/2025/2025_testrail-install-testrail-installation-wizard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/testrail-install.yaml
- https://support.testrail.com/hc/en-us/articles/7420786485908-Installing-TestRail
- https://support.testrail.com/hc/en-us/articles/7239821532820-Installing-TestRail
- https://support.testrail.com/hc/en-us/articles/43424239958036-Installing-TestRail-Windows
- https://support.testrail.com/hc/en-us/articles/13095111180052-Installing-TestRail-Unix-Linux-8-0-1-1029-version
- https://support.testrail.com/hc/en-us/articles/7235586557460-Installation-requirements
- https://support.testrail.com/hc/en-us/articles/35983967944852-Installing-TestRail-Windows-9-0-0-1091-version
