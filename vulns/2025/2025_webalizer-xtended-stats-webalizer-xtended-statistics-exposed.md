---
title: 'webalizer-xtended-stats: Webalizer Xtended Statistics Exposed'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Webalizer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/webalizer-xtended-stats.yaml
biupoc_url: https://poc.biu.life/ti/gTeqCxVjwo-qS5ef53TXEUd1vxkVLkXCxfzqUq37u67MKg7FMNuA9Acc4Xv0FsToB3yvFfdZteKsLDTD7R-hmt3y2qwEPHDWpg
references:
- https://mygit.osfipin.com/release/76892053
- https://www.scribd.com/document/750003702/nykaa
- https://www.patrickfrei.ch/webalizer/
- https://calomel.org/webalizer.html
---

# webalizer-xtended-stats: Webalizer Xtended Statistics Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gTeqCxVjwo-qS5ef53TXEUd1vxkVLkXCxfzqUq37u67MKg7FMNuA9Acc4Xv0FsToB3yvFfdZteKsLDTD7R-hmt3y2qwEPHDWpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Webalizer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Webalizer Xtended Statistics is exposed.

## PoC

```yaml
id: webalizer-xtended-stats

info:
  name: Webalizer Xtended Statistics Exposed
  author: ritikchaddha
  severity: low
  description: Webalizer Xtended Statistics is exposed.
  reference:
    - https://www.patrickfrei.ch/webalizer/
  metadata:
    verified: true
    max-request: 1
    google-query: inurl:"/usage/error_202109.html"
  tags: exposure,stats,webalizer,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/usage/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<TITLE>Webalizer</TITLE>'
          - 'SRC=menu.html'
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 490a0046304402203e58940f1db8a92ef2ce8c3f71f7a85e2aa10b50cd6e497b790fc6248b8f863b0220157b1788c378cbc68721772f7cabb0d016c6fedbd1fb9738bdd7ff25ec31a4c1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_webalizer-xtended-stats-webalizer-xtended-statistics-exposed.yaml`](../../pocs/2025/2025_webalizer-xtended-stats-webalizer-xtended-statistics-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/webalizer-xtended-stats.yaml
- https://mygit.osfipin.com/release/76892053
- https://www.scribd.com/document/750003702/nykaa
- https://www.patrickfrei.ch/webalizer/
- https://calomel.org/webalizer.html
