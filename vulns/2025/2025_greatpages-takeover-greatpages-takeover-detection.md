---
title: 'greatpages-takeover: GreatPages - Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: GreatPages
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/greatpages-takeover.yaml
biupoc_url: https://poc.biu.life/ti/HQSj5K1NoNRS6KZtjICch1lvtcAqJNYiNY9gbaA_8OE6pOL4Uhza-HF5XnVN8L45OlmyZdjsuPV9yj9fmdx7q1qW
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/greatpages-takeover.yaml
- https://pentest-tools.com/vulnerabilities-exploits/greatpages-takeover_27307
- https://s4e.io/tools/greatpages-takeover-detection-scanner
- https://cve.imfht.com/poc_detail/a40c3ae3a1897299d4294e23d992df569bb86c7f?lang=en
---

# greatpages-takeover: GreatPages - Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HQSj5K1NoNRS6KZtjICch1lvtcAqJNYiNY9gbaA_8OE6pOL4Uhza-HF5XnVN8L45OlmyZdjsuPV9yj9fmdx7q1qW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：GreatPages
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects potential subdomain takeover on GreatPages.com.br by identifying the default error message shown on unclaimed pages.

## PoC

```yaml
id: greatpages-takeover

info:
  name: GreatPages - Takeover Detection
  author: juliosmelo
  severity: high
  description: |
    Detects potential subdomain takeover on GreatPages.com.br by identifying the default error message shown on unclaimed pages.
  reference:
    - https://greatpages.com.br
  metadata:
    verified: true
    fofa-query: cname="cname.greatpages.com.br"
    max-request: 1
  tags: takeover,greatpages,vuln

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
          - "Página não encontrada (Erro 404)"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a00483046022100e6b2f0c75f0836778125bb768a0a05256bf5f6e845322aa72ff0b6f8fc16dce6022100cb43d52337eecf2487d7fc7a06f059bb7466fabe143b51ba1f56257eded4e802:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_greatpages-takeover-greatpages-takeover-detection.yaml`](../../pocs/2025/2025_greatpages-takeover-greatpages-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/greatpages-takeover.yaml
- https://pentest-tools.com/vulnerabilities-exploits/greatpages-takeover_27307
- https://s4e.io/tools/greatpages-takeover-detection-scanner
- https://cve.imfht.com/poc_detail/a40c3ae3a1897299d4294e23d992df569bb86c7f?lang=en
