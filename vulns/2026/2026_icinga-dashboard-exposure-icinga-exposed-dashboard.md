---
title: 'icinga-dashboard-exposure: Icinga Exposed Dashboard'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Icinga Dashboard
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/icinga-dashboard-exposure.yaml
biupoc_url: https://poc.biu.life/ti/1U5zZ99dWUa8xNW09hsc3iDM7Fze5kJYQvhTHJ2dN6AGPYdxz9818zMXB_ySskwKCX7FoRBbdSUpJjAXZW-o
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/icinga-dashboard-exposure.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/icinga-dashboard-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20851260844
- https://community.icinga.com/t/access-to-icinga-dashboard-without-authentication/1587
---

# icinga-dashboard-exposure: Icinga Exposed Dashboard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1U5zZ99dWUa8xNW09hsc3iDM7Fze5kJYQvhTHJ2dN6AGPYdxz9818zMXB_ySskwKCX7FoRBbdSUpJjAXZW-o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Icinga Dashboard
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Icinga Dashboard was exposed.

## PoC

```yaml
id: icinga-dashboard-exposure

info:
  name: Icinga Exposed Dashboard
  author: DhiyaneshDk
  severity: medium
  description: |
    Icinga Dashboard was exposed.
  reference:
    - https://icinga.com/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"icinga" html:"Statistics"
  tags: exposure,icinga,statistics,oos,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/icinga2"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Statistics", "Icinga")'
        condition: and
# digest: 4b0a00483046022100c19d26791175170addc0ee9e3c3cd137ddb1f8e7500ec4c2d376a0b1d36c9040022100b2eed8cf4ce1362d6d5c905cc9e27e8aa309d5ed2d39acb82967347ccada4f3e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_icinga-dashboard-exposure-icinga-exposed-dashboard.yaml`](../../pocs/2026/2026_icinga-dashboard-exposure-icinga-exposed-dashboard.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/icinga-dashboard-exposure.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/icinga-dashboard-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20851260844
- https://community.icinga.com/t/access-to-icinga-dashboard-without-authentication/1587
