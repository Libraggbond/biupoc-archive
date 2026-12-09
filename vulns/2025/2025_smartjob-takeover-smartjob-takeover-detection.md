---
title: 'smartjob-takeover: Smartjob Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Smartjob
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/smartjob-takeover.yaml
biupoc_url: https://poc.biu.life/ti/urJ6qIXzlV8-_P6GJqKcpmiyHSGLBh0mZGFOSK_rR8MuBGVf2526v8gP7OIIMGfCqL3QVnuX7ezVVTE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/smartjob-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=94f4e01212040755ee5ed3b7dd62f56c423d641d%2B69
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
- https://github.com/Elsfa7-110/kenzer-templates
- https://github.com/ping-0day/templates
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/139
- https://www.sentinelone.com/blog/re-assessing-risk-subdomain-takeovers-as-supply-chain-attacks/
---

# smartjob-takeover: Smartjob Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/urJ6qIXzlV8-_P6GJqKcpmiyHSGLBh0mZGFOSK_rR8MuBGVf2526v8gP7OIIMGfCqL3QVnuX7ezVVTE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Smartjob
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Smartjob takeover was detected.

## PoC

```yaml
id: smartjob-takeover

info:
  name: Smartjob Takeover Detection
  author: pdteam
  severity: high
  description: Smartjob takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/139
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
          - Job Board Is Unavailable
          - This job board website is either expired
          - This job board website is either expired or its domain name is invalid.

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a0048304602210092bf111da3ad143e71f3dc34ba4ba59c492b1be5a1c8f040eaa2f421847b5699022100d3a6c349050df2889d7457a028dad2cb82d9ec96098286ee273212fa6d1a3ae1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smartjob-takeover-smartjob-takeover-detection.yaml`](../../pocs/2025/2025_smartjob-takeover-smartjob-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/smartjob-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/smartjob-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=94f4e01212040755ee5ed3b7dd62f56c423d641d%2B69
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
- https://github.com/Elsfa7-110/kenzer-templates
- https://github.com/ping-0day/templates
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/139
- https://www.sentinelone.com/blog/re-assessing-risk-subdomain-takeovers-as-supply-chain-attacks/
