---
title: 'unauth-pact-broker: Unauth Pact Broker - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Unauth Pact Broker
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-pactbroker.yaml
biupoc_url: https://poc.biu.life/ti/-C-s07uYoVxJG-jwNI5GVc5oPbo5L_FQAaRQ7gttN2G1QguYbm_WIF5cTzr83ViNsnpz-2W-CggzOIrRUKyd
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.0
- https://github.com/projectdiscovery/nuclei-templates
---

# unauth-pact-broker: Unauth Pact Broker - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-C-s07uYoVxJG-jwNI5GVc5oPbo5L_FQAaRQ7gttN2G1QguYbm_WIF5cTzr83ViNsnpz-2W-CggzOIrRUKyd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Unauth Pact Broker
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthenticated access to Pact Broker, a repository for consumer-driven contracts and verification results.

## PoC

```yaml
id: unauth-pact-broker

info:
  name: Unauth Pact Broker - Detect
  author: pdteam
  severity: medium
  description: |
    Unauthenticated access to Pact Broker, a repository for consumer-driven contracts and verification results.
  reference:
    - https://docs.pact.io/pact_broker
    - https://github.com/pact-foundation/pact_broker
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 3
    shodan-query: 'title:"Pacts"'
    fofa-query: 'title="Pacts"'
    zoomeye-query: 'title:"Pacts"'
  tags: pactbroker,misconfig,unauth,pacts,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/pacts"
      - "{{BaseURL}}/ui/relationships"

    stop-at-first-match: true

    matchers-condition: or
    matchers:
      - type: dsl
        name: pact-broker-title
        dsl:
          - 'contains(body, "<title>Pacts</title>") || contains(body, "<title>Pact Broker</title>")'
          - 'status_code == 200'
        condition: and

      - type: dsl
        name: pact-broker-api
        dsl:
          - 'contains(body, "_links")'
          - 'contains(body, "pb:pacticipants") || contains(body, "pb:publish-pact") || contains(body, "pb:webhooks")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a004730450220086588acdd027ee7be92e009e797db8d247b1553c2b5fe15f40ba846bf63b199022100ce96959ecbd31f0bb39d3153d64cf4e2f51173a2ae3099904cd84da8371e1c60:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-pact-broker-unauth-pact-broker-detect.yaml`](../../pocs/2025/2025_unauth-pact-broker-unauth-pact-broker-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-pactbroker.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.0
- https://github.com/projectdiscovery/nuclei-templates
