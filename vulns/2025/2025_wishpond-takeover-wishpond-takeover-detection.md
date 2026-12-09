---
title: 'wishpond-takeover: Wishpond Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: wishpond
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wishpond-takeover.yaml
biupoc_url: https://poc.biu.life/ti/vWJutWDd44XUgyaM4lkqFYMSN-5Dn6jK5KlNXAKrwE91yt-xjhpKv9nBZZp6qjbqUZilM0umZca01zk
references:
- https://s4e.io/tools/wishpond-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/wishpond-takeover.yaml
- https://github.com/ping-0day/templates
- https://github.com/Elsfa7-110/kenzer-templates
- https://lude.rs/h4ck1ng/messing_nuclei_up.html
---

# wishpond-takeover: Wishpond Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vWJutWDd44XUgyaM4lkqFYMSN-5Dn6jK5KlNXAKrwE91yt-xjhpKv9nBZZp6qjbqUZilM0umZca01zk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：wishpond
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Wishpond takeover was detected.

## PoC

```yaml
id: wishpond-takeover

info:
  name: Wishpond Takeover Detection
  author: pdteam
  severity: high
  description: Wishpond takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz
  metadata:
    max-request: 1
  tags: takeover,wishpond,vuln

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
          - https://www.wishpond.com/404?campaign=true
          - 'Oops! There isn’t a Wishpond Campaign published to this page.'
        condition: or

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a00463044022077bafca5710d5b03dc6e87524abf6d471c8652732eac9563603110460c15d9a502200f17db2ff3d8fb9aa4fd895b4ba3649687b3d44394b42245442c8a290e5960bd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wishpond-takeover-wishpond-takeover-detection.yaml`](../../pocs/2025/2025_wishpond-takeover-wishpond-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wishpond-takeover.yaml
- https://s4e.io/tools/wishpond-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/wishpond-takeover.yaml
- https://github.com/ping-0day/templates
- https://github.com/Elsfa7-110/kenzer-templates
- https://lude.rs/h4ck1ng/messing_nuclei_up.html
