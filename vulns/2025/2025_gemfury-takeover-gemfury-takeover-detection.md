---
title: 'gemfury-takeover: Gemfury Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Gemfury
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/gemfury-takeover.yaml
biupoc_url: https://poc.biu.life/ti/Bqt-JoaQBiDXE9_3MInGDGVw133T-BDsAcwN-G1JQX02f2jC_v2mBVM_LNdNNheHDyGO6W1OgXelkw
references:
- https://s4e.io/tools/gemfury-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/gemfury-takeover.yaml
- https://khaledibnalwalid.wordpress.com/2020/06/25/gemfury-subdomain-takeover/
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/154
- https://gemfury.com/guide/custom-domains/
- https://gemfury.com/changelog/2024-09-18-security-improvements/
- https://www.linkedin.com/posts/ant%C3%B4nio-paulo_subdomain-takeover-via-gemfury-high-vulnerability-activity-7177449659324391424-eA4j
- https://github.com/ping-0day/templates/blob/main/gemfury-takeover.yaml
---

# gemfury-takeover: Gemfury Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bqt-JoaQBiDXE9_3MInGDGVw133T-BDsAcwN-G1JQX02f2jC_v2mBVM_LNdNNheHDyGO6W1OgXelkw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Gemfury
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Gemfury takeover was detected.

## PoC

```yaml
id: gemfury-takeover

info:
  name: Gemfury Takeover Detection
  author: pdteam,daffainfo
  severity: high
  description: Gemfury takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/154
  metadata:
    max-request: 1
  tags: takeover,gemfury,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 1

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        part: header
        words:
          - "Location: https://gemfury.com/404"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a004730450221009f685ed1f42ce0d169e9f9665d564785efa65dec5d4b14a468f2639dc381a2b602201fd6fb9eae7e68690d7f40c8cc92f89c213491b059482f8c432be5ca434f96a2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gemfury-takeover-gemfury-takeover-detection.yaml`](../../pocs/2025/2025_gemfury-takeover-gemfury-takeover-detection.yaml)


## 参考链接

- https://s4e.io/tools/gemfury-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/gemfury-takeover.yaml
- https://khaledibnalwalid.wordpress.com/2020/06/25/gemfury-subdomain-takeover/
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/154
- https://gemfury.com/guide/custom-domains/
- https://gemfury.com/changelog/2024-09-18-security-improvements/
- https://www.linkedin.com/posts/ant%C3%B4nio-paulo_subdomain-takeover-via-gemfury-high-vulnerability-activity-7177449659324391424-eA4j
- https://github.com/ping-0day/templates/blob/main/gemfury-takeover.yaml
