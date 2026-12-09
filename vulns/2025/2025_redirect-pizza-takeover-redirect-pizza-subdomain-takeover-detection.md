---
title: 'redirect-pizza-takeover: Redirect.pizza Subdomain Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: redirect-pizza
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/redirect-pizza-takeover.yaml
biupoc_url: https://poc.biu.life/ti/3e5ow39T0EhSdLx5-enCDRLVpRBEjX5NUiiGcFJl1dT7vFjPYZpKsf-0ISaE5CVqyP6KSbBCl1zxQn0IBx2weK9NYsuIxW87eY16czg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/redirect-pizza-takeover.yaml
- https://s4e.io/tools/redirectpizza-subdomain-takeover-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
---

# redirect-pizza-takeover: Redirect.pizza Subdomain Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3e5ow39T0EhSdLx5-enCDRLVpRBEjX5NUiiGcFJl1dT7vFjPYZpKsf-0ISaE5CVqyP6KSbBCl1zxQn0IBx2weK9NYsuIxW87eY16czg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：redirect-pizza
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Redirect.pizza subdomain takeover was detected.

## PoC

```yaml
id: redirect-pizza-takeover
info:
  name: Redirect.pizza Subdomain Takeover Detection
  author: Ranjan Kumar
  severity: high
  description: |
    Redirect.pizza subdomain takeover was detected.
  reference:
    - https://redirect.pizza/docs
  metadata:
    max-request: 1
    shodan-query: html:"redirect.pizza"
    fofa-query: body="redirect.pizza"
  tags: takeover,redirect-pizza,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip
          - contains_all(body, "Unable to redirect","redirect.pizza")
          - contains(content_type, "text/html")
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100eed61c9272ef0d6853d84b4599bf88e4d7d6cdf007944162f5d5201d6286330602205622b6b05220866b1c1fd02e0e357019541e9d52bc388fbd9a28ec814e90fb3c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_redirect-pizza-takeover-redirect-pizza-subdomain-takeover-detection.yaml`](../../pocs/2025/2025_redirect-pizza-takeover-redirect-pizza-subdomain-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/redirect-pizza-takeover.yaml
- https://s4e.io/tools/redirectpizza-subdomain-takeover-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
