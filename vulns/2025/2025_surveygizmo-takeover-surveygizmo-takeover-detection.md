---
title: 'surveygizmo-takeover: surveygizmo takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: surveygizmo
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/surveygizmo-takeover.yaml
biupoc_url: https://poc.biu.life/ti/l6zcdNbL2txJ3o8xXUBhz7cLhIYxIxangOQYrMnU8e8Axz3iNUqlPZNGw_EHlaWNoGh9kP0aBqTqLbMdbQ
references:
- https://github.com/ping-0day/templates/blob/main/surveygizmo-takeover.yaml
- https://github.com/edoardottt/takeover
- https://s4e.io/tools/surveygizmo-takeover-detection-scanner
- https://github.com/Stratus-Security/Subdominator
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
- https://bitpanic.medium.com/automating-subdomain-takeover-detection-a-step-by-step-guide-30d692f70752
- https://pentest-tools.com/docs/tools/subdomain-takeover
- https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/10-Test_for_Subdomain_Takeover
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/Elsfa7-110/kenzer-templates
---

# surveygizmo-takeover: surveygizmo takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l6zcdNbL2txJ3o8xXUBhz7cLhIYxIxangOQYrMnU8e8Axz3iNUqlPZNGw_EHlaWNoGh9kP0aBqTqLbMdbQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：surveygizmo
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

surveygizmo takeover was detected.

## PoC

```yaml
id: surveygizmo-takeover

info:
  name: surveygizmo takeover detection
  author: pdteam
  severity: high
  description: surveygizmo takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz
  metadata:
    max-request: 1
  tags: takeover,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        words:
          - data-html-name

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100d6514f6bd6a2a3aec9613a95ffe9ab3fa0f508c2cc715af08821a97c09d81d890220483e5a36e444deb131e8b256e7eebd2c2cdfa05395e9d3dc4f91714d363bf659:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_surveygizmo-takeover-surveygizmo-takeover-detection.yaml`](../../pocs/2025/2025_surveygizmo-takeover-surveygizmo-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/surveygizmo-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/surveygizmo-takeover.yaml
- https://github.com/edoardottt/takeover
- https://s4e.io/tools/surveygizmo-takeover-detection-scanner
- https://github.com/Stratus-Security/Subdominator
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
- https://bitpanic.medium.com/automating-subdomain-takeover-detection-a-step-by-step-guide-30d692f70752
- https://pentest-tools.com/docs/tools/subdomain-takeover
- https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/10-Test_for_Subdomain_Takeover
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/Elsfa7-110/kenzer-templates
