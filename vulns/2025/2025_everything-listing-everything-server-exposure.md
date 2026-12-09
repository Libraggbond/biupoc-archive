---
title: 'everything-listing: Everything Server Exposure'
cve: ''
severity: 高危
type: ''
vendor: voidtools
product: Everything Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/everything-listing.yaml
biupoc_url: https://poc.biu.life/ti/Co37CROcp79fI-qMY7v9gjdwaqwjt0iiB35a1XOT_dvfx18S1z4KQ9g_adSwn6FqAcRZAo7aHYBlDSEN
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/everything-listing.yaml
- https://www.voidtools.com/support/everything/everything_server/
- https://www.voidtools.com/forum/viewtopic.php?t=15000
- https://www.voidtools.com/forum/viewtopic.php?t=9794
---

# everything-listing: Everything Server Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Co37CROcp79fI-qMY7v9gjdwaqwjt0iiB35a1XOT_dvfx18S1z4KQ9g_adSwn6FqAcRZAo7aHYBlDSEN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Everything Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Everything is a freeware desktop search utility for Windows that can rapidly find files and folders by name.

## PoC

```yaml
id: everything-listing

info:
  name: Everything Server Exposure
  author: pussycat0x
  severity: high
  description: |
    Everything is a freeware desktop search utility for Windows that can rapidly find files and folders by name.
  reference:
    - https://www.voidtools.com/
  classification:
    cpe: cpe:2.3:a:voidtools:everything:*:*:*:*:*:*:*:*
  metadata:
    verified: 'true'
    max-request: 1
    vendor: voidtools
    product: everything
    shodan-query: http.favicon.hash:-977323269
  tags: exposure,everything,listing,voidtools,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>Everything</title>"
          - "indexof"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220070ba1c70e4323ec4c3bdb9d161cfa5e09f73a969cc9eabf24412ed16c1773980221008f250951f28f7b28cef83abfa0829bfc1bebbbe9a89b97a2525ff6039c8a19f4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_everything-listing-everything-server-exposure.yaml`](../../pocs/2025/2025_everything-listing-everything-server-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/everything-listing.yaml
- https://www.voidtools.com/support/everything/everything_server/
- https://www.voidtools.com/forum/viewtopic.php?t=15000
- https://www.voidtools.com/forum/viewtopic.php?t=9794
