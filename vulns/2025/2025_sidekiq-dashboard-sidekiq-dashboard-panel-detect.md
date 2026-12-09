---
title: 'sidekiq-dashboard: Sidekiq Dashboard Panel - Detect'
cve: ''
severity: 中危
type: ''
vendor: contribsys
product: Sidekiq Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/sidekiq-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/taftPcV2JRC3RNVFkW55GWTBWEY7fkTER1QueE848lkiKuPQnFDNiFoA0-bX9jdu6tyd2l0sZiVzipZM0hulkA
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/sidekiq-dashboard.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
---

# sidekiq-dashboard: Sidekiq Dashboard Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/taftPcV2JRC3RNVFkW55GWTBWEY7fkTER1QueE848lkiKuPQnFDNiFoA0-bX9jdu6tyd2l0sZiVzipZM0hulkA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Sidekiq Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Sidekiq Dashboard panel was detected.

## PoC

```yaml
id: sidekiq-dashboard

info:
  name: Sidekiq Dashboard Panel - Detect
  author: dhiyaneshDK,AmirMSafari
  severity: medium
  description: Sidekiq Dashboard panel was detected.
  reference:
    - https://sidekiq.org
    - https://github.com/mperham/sidekiq
    - https://github.com/mperham/sidekiq/wiki/Monitoring
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:contribsys:sidekiq:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: contribsys
    product: sidekiq
    fofa-query: title="sidekiq"
    shodan-query: http.title:"sidekiq"
    google-query: intitle:"sidekiq"
  tags: unauth,panel,sidekiq,contribsys,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/sidekiq"

    redirects: true
    max-redirects: 3

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - <title>Sidekiq</title>
          - <title>Sidekiq Enterprise</title>
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a57b975e6b33f65cc25761790f5e2e031e862b587596225944fbffed766c53bf02207b5c09b63c569dc8079763394c9be337757f5d32bf959354e4c1f1adebdf8738:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sidekiq-dashboard-sidekiq-dashboard-panel-detect.yaml`](../../pocs/2025/2025_sidekiq-dashboard-sidekiq-dashboard-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/sidekiq-dashboard.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/sidekiq-dashboard.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
