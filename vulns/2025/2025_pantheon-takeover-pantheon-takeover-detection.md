---
title: 'pantheon-takeover: Pantheon Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Pantheon
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/pantheon-takeover.yaml
biupoc_url: https://poc.biu.life/ti/-4EKeNa6RoBq-r3LD5cILF51F1rMgZDQAfrXTjaGFwCwu5yzWFK5QUmaqh_vPhYUqOJLb-72oz20bB0
references:
- https://github.com/ping-0day/templates/blob/main/pantheon-takeover.yaml
- https://medium.com/@hussain_0x3c/hostile-subdomain-takeover-using-pantheon-ebf4ab813111
- https://medium.com/@halilahmad/pantheon-subdomain-takeover-154f03a47057
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/24
- https://github.com/EdOverflow/can-i-take-over-xyz/discussions/474
- https://www.sprocketsecurity.com/blog/subdomain-takeovers-its-always-dns
- https://www.tenable.com/plugins/was/114146
---

# pantheon-takeover: Pantheon Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-4EKeNa6RoBq-r3LD5cILF51F1rMgZDQAfrXTjaGFwCwu5yzWFK5QUmaqh_vPhYUqOJLb-72oz20bB0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Pantheon
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Pantheon takeover was detected.

## PoC

```yaml
id: pantheon-takeover

info:
  name: Pantheon Takeover Detection
  author: pdteam
  severity: high
  description: Pantheon takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/24
    - https://medium.com/bug-bounty/how-i-took-over-several-stanford-subdomains-also-let-me-explain-you-the-pain-to-report-it-d84b08704be8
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
          - "The gods are wise, but do not know of the site which you seek."

      - type: dsl
        dsl:
          - '!contains(host,"apigee.io")'

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a0046304402206fa6a47df9312f40e91c67b2652fa82d1a794e94e18c686fcf42ab4eb234c29202201c6ff3dd5f1334d42f6f0d42d3da0dd9bbfdb6a07433f91f7f2aa249806573d2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pantheon-takeover-pantheon-takeover-detection.yaml`](../../pocs/2025/2025_pantheon-takeover-pantheon-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/pantheon-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/pantheon-takeover.yaml
- https://medium.com/@hussain_0x3c/hostile-subdomain-takeover-using-pantheon-ebf4ab813111
- https://medium.com/@halilahmad/pantheon-subdomain-takeover-154f03a47057
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/24
- https://github.com/EdOverflow/can-i-take-over-xyz/discussions/474
- https://www.sprocketsecurity.com/blog/subdomain-takeovers-its-always-dns
- https://www.tenable.com/plugins/was/114146
