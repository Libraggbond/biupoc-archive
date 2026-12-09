---
title: 'vernemq-status-page: VerneMQ Status Page'
cve: ''
severity: 低危
type: ''
vendor: ''
product: VerneMQ Status Page
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/vernemq-status-page.yaml
biupoc_url: https://poc.biu.life/ti/WDO7HFEiM4mw1wAGWxcibg7rsOmD7aQMQ6FlFnuIeBTUJJMxaY-tnNRdqeiWshEvG4GHhW29t7Ac
references:
- https://docs.vernemq.com/monitoring/status
- https://docs.vernemq.com/1.7.1/monitoring/status
- https://github.com/vernemq/vernemq/issues/669
- https://docs.vernemq.com/monitoring/health-check
- https://stackoverflow.com/questions/71824070/vernemq-status-page-refuses-to-connect
- https://github.com/vernemq/vernemq/blob/main/changelog.md
- https://medium.com/geekculture/part-1-vernemq-a-great-alternative-9ebf75486e81
- https://github.com/vernemq/vernemq/issues/1709
- https://newreleases.io/project/github/vernemq/vernemq/release/1.4.0
- https://newreleases.io/project/github/vernemq/vernemq/release/1.8.0
---

# vernemq-status-page: VerneMQ Status Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WDO7HFEiM4mw1wAGWxcibg7rsOmD7aQMQ6FlFnuIeBTUJJMxaY-tnNRdqeiWshEvG4GHhW29t7Ac) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：VerneMQ Status Page
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

VerneMQ Status Page is exposed.

## PoC

```yaml
id: vernemq-status-page

info:
  name: VerneMQ Status Page
  author: geeknik
  severity: low
  description: VerneMQ Status Page is exposed.
  reference:
    - https://github.com/vernemq/vernemq
  metadata:
    max-request: 1
  tags: misconfig,vernemq,status,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/status'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'VerneMQ'
          - 'Issues'
          - 'Cluster Overview'
          - 'Node Status'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022070ab87d68f56b6d9c22c3677afb723d2cf709e2d8f5d0dd5ea15e1c860d0e4880220203b86f97252a0eff23be43a31111255ee23072e3b2dcc1b9a60ee6edcf0a5ca:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vernemq-status-page-vernemq-status-page.yaml`](../../pocs/2025/2025_vernemq-status-page-vernemq-status-page.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/vernemq-status-page.yaml
- https://docs.vernemq.com/monitoring/status
- https://docs.vernemq.com/1.7.1/monitoring/status
- https://github.com/vernemq/vernemq/issues/669
- https://docs.vernemq.com/monitoring/health-check
- https://stackoverflow.com/questions/71824070/vernemq-status-page-refuses-to-connect
- https://github.com/vernemq/vernemq/blob/main/changelog.md
- https://medium.com/geekculture/part-1-vernemq-a-great-alternative-9ebf75486e81
- https://github.com/vernemq/vernemq/issues/1709
- https://newreleases.io/project/github/vernemq/vernemq/release/1.4.0
- https://newreleases.io/project/github/vernemq/vernemq/release/1.8.0
