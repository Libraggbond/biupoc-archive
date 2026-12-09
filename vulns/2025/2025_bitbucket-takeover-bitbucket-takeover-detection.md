---
title: 'bitbucket-takeover: Bitbucket Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: atlassian
product: Bitbucket
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/bitbucket-takeover.yaml
biupoc_url: https://poc.biu.life/ti/9lUGoX3Xc44RR5s5zLETYY27CPEKbZ_9AyDyjfHeWvHBOPu4n3IuL6F1mnI100Zs_RW9LmnrER3-hKXN
references:
- https://github.com/ping-0day/templates/blob/main/bitbucket-takeover.yaml
- https://s4e.io/tools/bitbucket-takeover-detection-scanner
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bitbucket-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/edoardottt/takeover
- https://github.com/Jakkxbt/SubTakeover-
---

# bitbucket-takeover: Bitbucket Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9lUGoX3Xc44RR5s5zLETYY27CPEKbZ_9AyDyjfHeWvHBOPu4n3IuL6F1mnI100Zs_RW9LmnrER3-hKXN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Bitbucket
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Bitbucket takeover was detected.

## PoC

```yaml
id: bitbucket-takeover

info:
  name: Bitbucket Takeover Detection
  author: pdteam
  severity: high
  description: Bitbucket takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz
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
          - "Repository not found"
        part: body

      - type: word
        words:
          - "text/plain"
        part: header

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a00483046022100a9bead36a322da1b9ea512cb229fda870d7b65bc5fa977c01152c935a396004f022100ef74cfb98b1827a8c8cf0a42fc62c89fed01edc9738e75c1856350ff1df09f40:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_bitbucket-takeover-bitbucket-takeover-detection.yaml`](../../pocs/2025/2025_bitbucket-takeover-bitbucket-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/bitbucket-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/bitbucket-takeover.yaml
- https://s4e.io/tools/bitbucket-takeover-detection-scanner
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bitbucket-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/edoardottt/takeover
- https://github.com/Jakkxbt/SubTakeover-
