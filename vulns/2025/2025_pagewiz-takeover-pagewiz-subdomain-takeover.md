---
title: 'pagewiz-takeover: Pagewiz subdomain takeover'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Pagewiz
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/pagewiz-takeover.yaml
biupoc_url: https://poc.biu.life/ti/JqGgACAJeGvl02nL--fmMK19orBVr_BvZUc4f-udPTPl7N8iPGtrziUakXrDJ2c8iqDqxygyr3m7
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/pagewiz-takeover.yaml
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/PushpenderIndia/subdover
---

# pagewiz-takeover: Pagewiz subdomain takeover

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JqGgACAJeGvl02nL--fmMK19orBVr_BvZUc4f-udPTPl7N8iPGtrziUakXrDJ2c8iqDqxygyr3m7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Pagewiz
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Pagewiz takeover was detected.

## PoC

```yaml
id: pagewiz-takeover

info:
  name: Pagewiz subdomain takeover
  author: brabbit10
  severity: high
  description: Pagewiz takeover was detected.
  reference:
    - https://help.pagewiz.com/hc/en-us/articles/115005391465-Page-URL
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
          - '404 - Page Not Found'
          - 'Start Your New Landing Page Now!'
          - 'pagewiz'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022012d2bfce117a11be88d17c8d57f52f51cedd565abc23f802fbfcea42859bb148022100d0ae79ee7355c30f25568fc9557d925863a08bf52452dbdc01344641d6332880:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pagewiz-takeover-pagewiz-subdomain-takeover.yaml`](../../pocs/2025/2025_pagewiz-takeover-pagewiz-subdomain-takeover.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/pagewiz-takeover.yaml
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/PushpenderIndia/subdover
