---
title: 'squadcast-takeover: Squadcast Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: squadcast
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/squadcast-takeover.yaml
biupoc_url: https://poc.biu.life/ti/BAgsE8hGbYP-dsdgrQudaOSHaRXeIt9Z7QZQZVYtJ8xMBZQr3xQYJV2V8bBbivYEmiEgolozgb8vAph1
references:
- https://s4e.io/tools/squadcast-takeover-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.6
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/squadcast-takeover.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
---

# squadcast-takeover: Squadcast Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BAgsE8hGbYP-dsdgrQudaOSHaRXeIt9Z7QZQZVYtJ8xMBZQr3xQYJV2V8bBbivYEmiEgolozgb8vAph1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：squadcast
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: squadcast-takeover

info:
  name: Squadcast Takeover Detection
  author: philippedelteil
  severity: high
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/398
  metadata:
    max-request: 1
  tags: takeover,squadcast,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        words:
          - 'There doesn’t seem to be an active status page associated with this URL.'
          - 'Please check the URL and try again.'
        condition: and

      - type: status
        status:
          - 404

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a004830460221009b6f570c1240e8320fa42ff286bea1a4a4ef71bcec8be598809dd6fb9cccc98a022100ca97588cf3f98a0561ebc5a8f8bdc7e13188fab9b10b8c49af843f26f9e6087b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_squadcast-takeover-squadcast-takeover-detection.yaml`](../../pocs/2025/2025_squadcast-takeover-squadcast-takeover-detection.yaml)


## 参考链接

- https://s4e.io/tools/squadcast-takeover-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.6
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/squadcast-takeover.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
