---
title: 'worksites-takeover: Worksites Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Worksites Takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/worksites-takeover.yaml
biupoc_url: https://poc.biu.life/ti/VpSlBeyidvsyGVo9L1ZfZJU9Rk8nfAl9d3PjjaD95BCPijTTJxFysH48qpgDQJbjVxuoWTQhNE4sfSJG
references:
- https://beaglesecurity.com/blog/vulnerability/worksites-takeover-detection.html
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/142
- https://melbadry9.gitbook.io/blog/dangling-dns/xyz-services/ddns-worksites
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/ping-0day/templates/blob/main/worksite-takeover-workflow.yaml
---

# worksites-takeover: Worksites Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VpSlBeyidvsyGVo9L1ZfZJU9Rk8nfAl9d3PjjaD95BCPijTTJxFysH48qpgDQJbjVxuoWTQhNE4sfSJG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Worksites Takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Worksites takeover was detected.

## PoC

```yaml
id: worksites-takeover

info:
  name: Worksites Takeover Detection
  author: melbadry9,dogasantos
  severity: high
  description: Worksites takeover was detected.
  reference:
    - https://melbadry9.gitbook.io/blog/dangling-dns/xyz-services/ddns-worksites
  metadata:
    verified: true
    max-request: 2
  tags: takeover,dns,vuln

dns:
  - name: "{{FQDN}}"
    type: A
    class: inet
    recursion: true
    retries: 3
    matchers:
      - type: word
        words:
          - "69.164.223.206"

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
          - "Company Not Found"
          - "worksites.net"
        condition: and

      - type: status
        status:
          - 404

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a00483046022100a173c7dcbbb73bd7ce48d8067d2f8d368cf9d714ad390eeedc4722da52dfb7ea022100c535acf3abd79a552be49c0d1757c6d0e7d4f9ef40c84d5af621955a74111c19:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_worksites-takeover-worksites-takeover-detection.yaml`](../../pocs/2025/2025_worksites-takeover-worksites-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/worksites-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/worksites-takeover-detection.html
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/142
- https://melbadry9.gitbook.io/blog/dangling-dns/xyz-services/ddns-worksites
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/ping-0day/templates/blob/main/worksite-takeover-workflow.yaml
