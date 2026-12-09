---
title: 'deployment-interface-exposed: Deployment Management Interface - Exposed'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Deployment Management Interface
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/deployment-interface-exposed.yaml
biupoc_url: https://poc.biu.life/ti/pjxDOWUrzH4lzPpUhf09xgR0XazPsUrNgEXuUOYutOVGtmFLIv45vwDj98zhb8qq1OV5giDjB9QEjOkRACYFyFgeFqVCSi1zUEs
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.3
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/deployment-interface-exposed.yaml
- https://gitee.com/k1tter/nuclei-templates
- https://www.cisa.gov/news-events/directives/bod-23-02-implementation-guidance-mitigating-risk-internet-exposed-management-interfaces
- https://www.securityweek.com/hundreds-of-devices-with-internet-exposed-management-interface-found-in-us-agencies/
- https://blog.apnic.net/2022/10/21/management-interfaces-attack-surface-hidden-in-plain-sight/
---

# deployment-interface-exposed: Deployment Management Interface - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pjxDOWUrzH4lzPpUhf09xgR0XazPsUrNgEXuUOYutOVGtmFLIv45vwDj98zhb8qq1OV5giDjB9QEjOkRACYFyFgeFqVCSi1zUEs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Deployment Management Interface
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Deployment Management Interface is exposed. This exposure could potentially allow unauthorized access to the management interface

## PoC

```yaml
id: deployment-interface-exposed

info:
  name: Deployment Management Interface - Exposed
  author: DhiyaneshDK
  severity: medium
  description: |
   Deployment Management Interface is exposed. This exposure could potentially allow unauthorized access to the management interface
  metadata:
    verified: true
    max-request: 1
  tags: deployment,management,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Deployment Management Interface</title>"

      - type: status
        status:
          - 200
# digest: 490a00463044022025fcbc0abfd2caeb689e9ef8df25cffd2ff88d8bcc20782f90446309a86c7acb022067c9cbce94942324946ae76cf32fb17a188cc63d2100eddbf82c4261d3d5deda:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_deployment-interface-exposed-deployment-management-interface-exposed.yaml`](../../pocs/2025/2025_deployment-interface-exposed-deployment-management-interface-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/deployment-interface-exposed.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.3
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/deployment-interface-exposed.yaml
- https://gitee.com/k1tter/nuclei-templates
- https://www.cisa.gov/news-events/directives/bod-23-02-implementation-guidance-mitigating-risk-internet-exposed-management-interfaces
- https://www.securityweek.com/hundreds-of-devices-with-internet-exposed-management-interface-found-in-us-agencies/
- https://blog.apnic.net/2022/10/21/management-interfaces-attack-surface-hidden-in-plain-sight/
