---
title: 'questdb-console: QuestDB Console - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: questdb console
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/questdb-console.yaml
biupoc_url: https://poc.biu.life/ti/q_y62vO87RYLc8TbC-uv7e9Tgw5Er5z4Uh7_cKQ8eCbJ-JBEG5BrLQ33pz8OhgZnjcDDCAA8OUzUiQ
references:
- https://www.scribd.com/document/750003702/nykaa
- https://questdb.com/docs/getting-started/web-console/overview/
- https://demo.questdb.io/index.html
- https://github.com/questdb/questdb-quickstart
- https://questdb.com/blog/questdb-8-2-2/
- https://oneuptime.com/blog/post/2026-03-02-how-to-install-and-configure-questdb-on-ubuntu/view
- https://community.questdb.com/t/python-and-questdb-console-timing-discrepency-by-a-large-amount/924
---

# questdb-console: QuestDB Console - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q_y62vO87RYLc8TbC-uv7e9Tgw5Er5z4Uh7_cKQ8eCbJ-JBEG5BrLQ33pz8OhgZnjcDDCAA8OUzUiQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：questdb console
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

QuestDB console was detected.

## PoC

```yaml
id: questdb-console

info:
  name: QuestDB Console - Detect
  author: tess
  severity: medium
  description: QuestDB console was detected.
  reference:
    - https://questdb.io/docs/develop/web-console/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"QuestDB · Console"
  tags: misconfig,questdb,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "QuestDB · Console"
          - "Server rejected file due to unsupported file format."
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a004630440220376c800a35d00a34f92a993cd9fa0ea6684001a54faf1a40c2de295e79bcc9cd0220495cd1d54ddd986f0f09e662f0c1c7da5120823fc32a09459cdc92b09a2b5a9f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_questdb-console-questdb-console-detect.yaml`](../../pocs/2025/2025_questdb-console-questdb-console-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/questdb-console.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://questdb.com/docs/getting-started/web-console/overview/
- https://demo.questdb.io/index.html
- https://github.com/questdb/questdb-quickstart
- https://questdb.com/blog/questdb-8-2-2/
- https://oneuptime.com/blog/post/2026-03-02-how-to-install-and-configure-questdb-on-ubuntu/view
- https://community.questdb.com/t/python-and-questdb-console-timing-discrepency-by-a-large-amount/924
