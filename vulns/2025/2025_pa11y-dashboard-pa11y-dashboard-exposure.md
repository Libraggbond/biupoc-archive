---
title: 'pa11y-dashboard: Pa11y Dashboard Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: pa11y
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/pa11y-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/oNtjM_QZvBfeGYaoFWNussf3J4GiCt1Tk6S3UNtLfaEeqOUQuZsBmtupy4uhUc4nt16_cNPA0bo
references:
- https://github.com/pa11y/pa11y-dashboard
- https://pa11y.org/
- https://www.lullabot.com/articles/monitoring-web-accessibility-compliance-with-pa11y-dashboard
- https://una.im/pa11y-dash/
- https://medium.com/@menidhikjha/setting-up-pa11y-dashboard-988f61e2154
- https://projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
---

# pa11y-dashboard: Pa11y Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oNtjM_QZvBfeGYaoFWNussf3J4GiCt1Tk6S3UNtLfaEeqOUQuZsBmtupy4uhUc4nt16_cNPA0bo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：pa11y
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Pa11y Dashboard is exposed.

## PoC

```yaml
id: pa11y-dashboard

info:
  name: Pa11y Dashboard Exposure
  author: tess
  severity: low
  description: Pa11y Dashboard is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Pa11y Dashboard"
  tags: misconfig,exposure,pa11y,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Pa11y Dashboard"
          - "Add new URL"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100bd3ca3492a3218ecc34074e0c157c5f70396635ab6ff06186b3e0db662581cb6022100edfdba5b1b9c2182e4bbecee46f0d816f7c9f5d8bdb4528620e42fa138d41356:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pa11y-dashboard-pa11y-dashboard-exposure.yaml`](../../pocs/2025/2025_pa11y-dashboard-pa11y-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/pa11y-dashboard.yaml
- https://github.com/pa11y/pa11y-dashboard
- https://pa11y.org/
- https://www.lullabot.com/articles/monitoring-web-accessibility-compliance-with-pa11y-dashboard
- https://una.im/pa11y-dash/
- https://medium.com/@menidhikjha/setting-up-pa11y-dashboard-988f61e2154
- https://projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
