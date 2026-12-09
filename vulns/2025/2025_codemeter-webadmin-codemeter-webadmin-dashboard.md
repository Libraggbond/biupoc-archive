---
title: 'codemeter-webadmin: CodeMeter Webadmin Dashboard'
cve: ''
severity: 低危
type: ''
vendor: wibu
product: codemeter-webadmin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/codemeter-webadmin.yaml
biupoc_url: https://poc.biu.life/ti/u410IYVfYFV5pu_l9fLk2GLnSTsl_Br7dQDJwM_x6wlWZK10bQVACAyWqE_99h6DgOwkd34kKN1pG1PQEx-Y
references:
- https://www.wibu.com/support/faq/codemeter-webadmin.html
- https://docs.vizrt.com/vizrt-licensing-guide/3.1/CodeMeter_WebAdmin.html
- https://community.graphisoft.com/t5/Licensing/CodeMeter-WebAdmin/ta-p/303528
- https://www.wibu.com/us/products/codemeter/runtime.html
- https://help.napa.fi/design/public/setup/20241/en/codemeter-webadmin.html
- https://www.wibu.com/us/magazine/keynote-articles/keynote/detail/the-new-look-of-webadmin.html
- https://license.wibu.com/
- https://www.wibu.com/s/detail/why-does-codemeter-webadmin-display-an-empty-page-in-the-browser.html
---

# codemeter-webadmin: CodeMeter Webadmin Dashboard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u410IYVfYFV5pu_l9fLk2GLnSTsl_Br7dQDJwM_x6wlWZK10bQVACAyWqE_99h6DgOwkd34kKN1pG1PQEx-Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：codemeter-webadmin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

CodeMeter Webadmin Dashboard is exposed.

## PoC

```yaml
id: codemeter-webadmin

info:
  name: CodeMeter Webadmin Dashboard
  author: DhiyaneshDk
  severity: low
  description: CodeMeter Webadmin Dashboard is exposed.
  classification:
    cpe: cpe:2.3:a:wibu:codemeter:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: wibu
    product: codemeter
    shodan-query: html:"CodeMeter"
  tags: misconfig,exposure,codemeter,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/index.html'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'WebAdmin | Dashboard'
          - 'CodeMeter'
        condition: and

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a9d29e3cb3e4be3be19bf2373fa61b4953ebe420f0cdb21675b44e5656b15c5e022054778b9a5d1ecf8b735f08cfc1f5b8c382f1acdef32632848e49702efdf93599:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_codemeter-webadmin-codemeter-webadmin-dashboard.yaml`](../../pocs/2025/2025_codemeter-webadmin-codemeter-webadmin-dashboard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/codemeter-webadmin.yaml
- https://www.wibu.com/support/faq/codemeter-webadmin.html
- https://docs.vizrt.com/vizrt-licensing-guide/3.1/CodeMeter_WebAdmin.html
- https://community.graphisoft.com/t5/Licensing/CodeMeter-WebAdmin/ta-p/303528
- https://www.wibu.com/us/products/codemeter/runtime.html
- https://help.napa.fi/design/public/setup/20241/en/codemeter-webadmin.html
- https://www.wibu.com/us/magazine/keynote-articles/keynote/detail/the-new-look-of-webadmin.html
- https://license.wibu.com/
- https://www.wibu.com/s/detail/why-does-codemeter-webadmin-display-an-empty-page-in-the-browser.html
