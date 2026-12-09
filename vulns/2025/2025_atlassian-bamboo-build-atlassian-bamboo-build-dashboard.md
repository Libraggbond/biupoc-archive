---
title: 'atlassian-bamboo-build: Atlassian Bamboo Build Dashboard'
cve: ''
severity: ''
type: ''
vendor: atlassian
product: atlassian-bamboo-build
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/atlassian-bamboo-build.yaml
biupoc_url: https://poc.biu.life/ti/wKYe5Yqn8XW0K6tVGwjj7Lj4mfzNk0EBMvMDITOtFOPQNN-KMrIlV7U47t5C9_jYJ9-SXQHIsAw5AnLs_v-p-ENWGfY
references:
- https://confluence.atlassian.com/spaces/BAMBOO/pages/289277289/Using+the+Bamboo+dashboard
- https://itbamboo.dyson.com/
- https://community.atlassian.com/forums/Bamboo-questions/How-do-I-sort-the-Bamboo-Build-Dashboard/qaq-p/1631149
- https://confluence.atlassian.com/spaces/BAMBOO/pages/289276861/Viewing+a+plan+s+build+information
- https://www.atlassian.com/software/bamboo
- https://community.atlassian.com/forums/Bamboo-questions/Bamboo-Build-Dashboard-Customizing/qaq-p/664250
- https://grafana.com/grafana/dashboards/12582-atassian-bamboo/
- https://s4e.io/tools/atlassian-bamboo-build-dashboard-security-misconfiguration-scanner
- https://confluence.atlassian.com/bamboo/using-the-bamboo-dashboard-289277289.html
---

# atlassian-bamboo-build: Atlassian Bamboo Build Dashboard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wKYe5Yqn8XW0K6tVGwjj7Lj4mfzNk0EBMvMDITOtFOPQNN-KMrIlV7U47t5C9_jYJ9-SXQHIsAw5AnLs_v-p-ENWGfY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：atlassian-bamboo-build
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: atlassian-bamboo-build

info:
  name: Atlassian Bamboo Build Dashboard
  author: DhiyaneshDK
  severity: unknown
  classification:
    cpe: cpe:2.3:a:atlassian:bamboo:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: atlassian
    product: bamboo
    shodan-query: title:"Build Dashboard - Atlassian Bamboo"
  tags: misconfig,atlassian,bamboo,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/allPlans.action"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<th>Project</th>"
          - "<th>Plan</th>"
          - "<th>Build</th>"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022004becea0b0db535b03906e6943583fe99f64b64978beeebf38ca768057cec1c902210099f05ffb6a1ae619ed65a5d388bfbdb7ad76121d8982d697426ef4efc450d23e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_atlassian-bamboo-build-atlassian-bamboo-build-dashboard.yaml`](../../pocs/2025/2025_atlassian-bamboo-build-atlassian-bamboo-build-dashboard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/atlassian-bamboo-build.yaml
- https://confluence.atlassian.com/spaces/BAMBOO/pages/289277289/Using+the+Bamboo+dashboard
- https://itbamboo.dyson.com/
- https://community.atlassian.com/forums/Bamboo-questions/How-do-I-sort-the-Bamboo-Build-Dashboard/qaq-p/1631149
- https://confluence.atlassian.com/spaces/BAMBOO/pages/289276861/Viewing+a+plan+s+build+information
- https://www.atlassian.com/software/bamboo
- https://community.atlassian.com/forums/Bamboo-questions/Bamboo-Build-Dashboard-Customizing/qaq-p/664250
- https://grafana.com/grafana/dashboards/12582-atassian-bamboo/
- https://s4e.io/tools/atlassian-bamboo-build-dashboard-security-misconfiguration-scanner
- https://confluence.atlassian.com/bamboo/using-the-bamboo-dashboard-289277289.html
