---
title: 'qvidium-management-system-exposed: QVidium Management System Exposed'
cve: ''
severity: 中危
type: ''
vendor: ''
product: qvidium-management-system-exposed
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/qvidium-management-system-exposed.yaml
biupoc_url: https://poc.biu.life/ti/zKjfK_9J2xxUV1R3xloDdlZ6e06gtl_UgHdDAU9XXFUJWU2FMCUvt85y5TdSM_lRHf8iWa9586ZiLnXERzxBbHhE550Ns5kKDVLg
references:
- https://s4e.io/tools/qvidium-management-system-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/qvidium-management-system-exposed.yaml
- https://qvidium.tv/
---

# qvidium-management-system-exposed: QVidium Management System Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zKjfK_9J2xxUV1R3xloDdlZ6e06gtl_UgHdDAU9XXFUJWU2FMCUvt85y5TdSM_lRHf8iWa9586ZiLnXERzxBbHhE550Ns5kKDVLg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：qvidium-management-system-exposed
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

QVidium Management System is Exposed.

## PoC

```yaml
id: qvidium-management-system-exposed

info:
  name: QVidium Management System Exposed
  author: tess
  severity: medium
  description: QVidium Management System is Exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"QVidium Management"
  tags: misconfig,qvidium,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'QVidium Management'
          - 'src="/cgi-bin/banner.cgi'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100c978d4f0677f52c6b4b875757116442b190ddcdba5f36532c3702448012e0f2a022100e04c21112ea2b144ae4f879fe6b36f592e69fc37570c7a888ef593c470a3c236:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_qvidium-management-system-exposed-qvidium-management-system-exposed.yaml`](../../pocs/2025/2025_qvidium-management-system-exposed-qvidium-management-system-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/qvidium-management-system-exposed.yaml
- https://s4e.io/tools/qvidium-management-system-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/qvidium-management-system-exposed.yaml
- https://qvidium.tv/
