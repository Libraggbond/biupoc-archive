---
title: 'uptime-takeover: Uptime Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: uptime
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/uptime-takeover.yaml
biupoc_url: https://poc.biu.life/ti/C0RqLKux13OwHW1dk8vBJoYepJXIcSVFch5WwLxqrJ0nyCyikdsN51TLuZaj8NNIqibfsGP3OxlW
references:
- https://s4e.io/tools/uptimerobot-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/45
- https://hackerone.com/reports/824909
- https://www.reddit.com/r/bugbounty/comments/1hs21kh/uptimerobot_subdomain_takeover/
- https://mygit.osfipin.com/release/152181209
- https://vulners.com/hackerone/H1:824909
- https://www.scribd.com/document/750003702/nykaa
---

# uptime-takeover: Uptime Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C0RqLKux13OwHW1dk8vBJoYepJXIcSVFch5WwLxqrJ0nyCyikdsN51TLuZaj8NNIqibfsGP3OxlW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：uptime
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: uptime-takeover

info:
  name: Uptime Takeover Detection
  author: philippedelteil
  severity: high
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/368
  metadata:
    max-request: 1
  tags: takeover,uptime,vuln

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
        part: body
        words:
          - '<html><body>You are being <a href="https://uptime.betterstack.com">redirected</a>.</body></html>'

      - type: status
        status:
          - 302

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100c2470fe0256242d45d0761be8bebdf2b4448ba227da35a0d3bb56d11a1150c630220455a5759545b0ad7589477bf66bf07b89aee42e41f2417ab01d581d52735185d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_uptime-takeover-uptime-takeover-detection.yaml`](../../pocs/2025/2025_uptime-takeover-uptime-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/uptime-takeover.yaml
- https://s4e.io/tools/uptimerobot-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/45
- https://hackerone.com/reports/824909
- https://www.reddit.com/r/bugbounty/comments/1hs21kh/uptimerobot_subdomain_takeover/
- https://mygit.osfipin.com/release/152181209
- https://vulners.com/hackerone/H1:824909
- https://www.scribd.com/document/750003702/nykaa
