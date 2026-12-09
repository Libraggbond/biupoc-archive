---
title: 'announcekit-takeover: Announcekit Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Announcekit
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/announcekit-takeover.yaml
biupoc_url: https://poc.biu.life/ti/DJy5LjVJytAVr_XHRNRwXuA_yoJfSPr1YgJoF4tjwLpKXtGFeNeDa67T7IDBkIJ1WPnvnl8msDQ3-nR0MN0
references:
- https://github.com/ping-0day/templates/blob/main/announcekit-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/228
- https://melbadry9.gitbook.io/blog/dangling-dns/xyz-services/ddns-worksites
- https://www.tenable.com/plugins/was/114146
- https://github.com/Stratus-Security/Subdominator
- https://github.com/projectdiscovery/nuclei-templates/pull/2418
---

# announcekit-takeover: Announcekit Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DJy5LjVJytAVr_XHRNRwXuA_yoJfSPr1YgJoF4tjwLpKXtGFeNeDa67T7IDBkIJ1WPnvnl8msDQ3-nR0MN0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Announcekit
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Announcekit takeover was detected.

## PoC

```yaml
id: announcekit-takeover

info:
  name: Announcekit Takeover Detection
  author: melbadry9
  severity: high
  description: Announcekit takeover was detected.
  reference:
    - https://blog.melbadry9.xyz/dangling-dns/xyz-services/dangling-dns-announcekit
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/228
  metadata:
    max-request: 1
  tags: takeover,announcekit,vuln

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
          - 'Error 404 - AnnounceKit'

      - type: status
        status:
          - 404

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022016eb81114714a060777d8d822cf3d47970231801a8f505255a92684ced0999b5022100a10c85ac083756ba67e13596507854e8e146020113b92a11542869193eae6608:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_announcekit-takeover-announcekit-takeover-detection.yaml`](../../pocs/2025/2025_announcekit-takeover-announcekit-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/announcekit-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/announcekit-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/228
- https://melbadry9.gitbook.io/blog/dangling-dns/xyz-services/ddns-worksites
- https://www.tenable.com/plugins/was/114146
- https://github.com/Stratus-Security/Subdominator
- https://github.com/projectdiscovery/nuclei-templates/pull/2418
