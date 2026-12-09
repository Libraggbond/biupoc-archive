---
title: 'bigcartel-takeover: Bigcartel Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: bigcartel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/bigcartel-takeover.yaml
biupoc_url: https://poc.biu.life/ti/q345Mz_MC9VCvIQ9hMuwg454z8RgoFhJmXEOyUxSdzeDQPVxUvghw4YwkIHmbsMwDfzad-6OcY7ChP6V
references:
- https://beaglesecurity.com/blog/vulnerability/bigcartel-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/bigcartel-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/158
- https://s4e.io/tools/bigcartel-takeover-detection-scanner
- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/refs/heads/main/http/takeovers/bigcartel-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
---

# bigcartel-takeover: Bigcartel Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q345Mz_MC9VCvIQ9hMuwg454z8RgoFhJmXEOyUxSdzeDQPVxUvghw4YwkIHmbsMwDfzad-6OcY7ChP6V) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：bigcartel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Bigcartel takeover was detected.

## PoC

```yaml
id: bigcartel-takeover

info:
  name: Bigcartel Takeover Detection
  author: pdteam
  severity: high
  description: Bigcartel takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/158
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
          - "<h1>Oops! We couldn&#8217;t find that page.</h1>"

      - type: dsl
        dsl:
          - '!contains(host,"bigcartel.com")'

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a0048304602210095db7a05df85c8e352fda8db6dfa388a60ebb334049d0d675217756833233ba2022100812cf1bd36fae20099084e6111ea13e488ab4d0966c1cf16e890314fad37c2b3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_bigcartel-takeover-bigcartel-takeover-detection.yaml`](../../pocs/2025/2025_bigcartel-takeover-bigcartel-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/bigcartel-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/bigcartel-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/bigcartel-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/158
- https://s4e.io/tools/bigcartel-takeover-detection-scanner
- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/refs/heads/main/http/takeovers/bigcartel-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
