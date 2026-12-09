---
title: 'wordpress-takeover: WordPress takeover detection'
cve: ''
severity: 高危
type: ''
vendor: wordpress
product: WordPress
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wordpress-takeover.yaml
biupoc_url: https://poc.biu.life/ti/5pjD5hwe4vyCirGJifLwuJzGDaDklgpWyXXJIv61DmI-ZrzxLqsHRcElTQJByszqDRjGxhpM_yc4x7VhdqA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wordpress-takeover.yaml
- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/refs/heads/main/http/takeovers/wordpress-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/wordpress-takeover.yaml
- https://s4e.io/tools/wordpress-takeover-detection-scanner
---

# wordpress-takeover: WordPress takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5pjD5hwe4vyCirGJifLwuJzGDaDklgpWyXXJIv61DmI-ZrzxLqsHRcElTQJByszqDRjGxhpM_yc4x7VhdqA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：WordPress
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Bigcartel takeover was detected.

## PoC

```yaml
id: wordpress-takeover

info:
  name: WordPress takeover detection
  author: pdteam,geeknik
  severity: high
  description: Bigcartel takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/pull/176
    - https://hackerone.com/reports/274336
  metadata:
    max-request: 1
  tags: takeover,wordpress,hackerone,vuln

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
          - "Do you want to register"
          - ".wordpress.com</em> doesn&#8217;t&nbsp;exist"
        condition: and

      - type: word
        words:
          - "cannot be registered"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a00483046022100e220a42f9ff9b7cd3dafc63a868b2ad63a37bb72cd634317c3ed5bb8af7d08b9022100fe2379f5a580dbfc131648eb2dfe8dd5f5052a331d6bd31471661ae887912eed:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wordpress-takeover-wordpress-takeover-detection.yaml`](../../pocs/2025/2025_wordpress-takeover-wordpress-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wordpress-takeover.yaml
- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/refs/heads/main/http/takeovers/wordpress-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/wordpress-takeover.yaml
- https://s4e.io/tools/wordpress-takeover-detection-scanner
