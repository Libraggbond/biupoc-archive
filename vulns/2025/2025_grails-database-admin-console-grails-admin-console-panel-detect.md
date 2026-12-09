---
title: 'grails-database-admin-console: Grails Admin Console Panel - Detect'
cve: ''
severity: 中危
type: ''
vendor: grails
product: grails database admin console
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/grails-database-admin-console.yaml
biupoc_url: https://poc.biu.life/ti/rOGAdfo24v6WsHQB1Wt8OZIaS1yfa0QKDz9v8bBTNfO6yPjpY7eb6xUvi8Z4nmmNS6RVCW5wH7Psif0sbQk55IzBSRJf6zftID1BbJkndC8
references:
- https://www.invicti.com/web-application-vulnerabilities/grails-database-console
- https://www.acunetix.com/vulnerabilities/web/grails-database-console/
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://github.com/emadshanab/Some-BugBounty-Tips-from-my-Twitter-feed/blob/main/README.md
- https://www.scribd.com/document/750003702/nykaa
---

# grails-database-admin-console: Grails Admin Console Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rOGAdfo24v6WsHQB1Wt8OZIaS1yfa0QKDz9v8bBTNfO6yPjpY7eb6xUvi8Z4nmmNS6RVCW5wH7Psif0sbQk55IzBSRJf6zftID1BbJkndC8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：grails database admin console
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Grails Admin Console panel was detected.

## PoC

```yaml
id: grails-database-admin-console

info:
  name: Grails Admin Console Panel - Detect
  author: emadshanab
  severity: medium
  description: Grails Admin Console panel was detected.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/grails-database-console/
    - http://h2database.com/html/quickstart.html#h2_console
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:grails:grails:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    vendor: grails
    product: grails
  tags: grails,panel,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}/dbconsole/'
      - '{{BaseURL}}/h2-console/'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>H2 Console</title>"

      - type: word
        words:
          - "Sorry, remote connections ('webAllowOthers') are disabled on this server"
        negative: true
# digest: 4a0a00473045022021fe6e0ef72f15fffda92875e92f89abdf9291e0b1e64f435765dd9564874cf8022100b7423fc8c549f6a3334d56ab6cf0a0b8c82c39da24f5f01894776cdd701e1008:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_grails-database-admin-console-grails-admin-console-panel-detect.yaml`](../../pocs/2025/2025_grails-database-admin-console-grails-admin-console-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/grails-database-admin-console.yaml
- https://www.invicti.com/web-application-vulnerabilities/grails-database-console
- https://www.acunetix.com/vulnerabilities/web/grails-database-console/
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://github.com/emadshanab/Some-BugBounty-Tips-from-my-Twitter-feed/blob/main/README.md
- https://www.scribd.com/document/750003702/nykaa
