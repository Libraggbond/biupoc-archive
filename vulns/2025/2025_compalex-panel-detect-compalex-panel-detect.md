---
title: 'compalex-panel-detect: Compalex Panel - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Compalez Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/compalex-panel-detect.yaml
biupoc_url: https://poc.biu.life/ti/32Zir3-Q5Q2Y1WAlYa4r9o4s5xZsspCPnJ1mq2NMQvixijhPcRkIaJgrJGAW11Zv2jVchPXTDVv8azs
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/compalex-panel-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/15624
- https://github.com/projectdiscovery/nuclei-templates/issues/11244
---

# compalex-panel-detect: Compalex Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/32Zir3-Q5Q2Y1WAlYa4r9o4s5xZsspCPnJ1mq2NMQvixijhPcRkIaJgrJGAW11Zv2jVchPXTDVv8azs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Compalez Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: compalex-panel-detect

info:
  name: Compalex Panel - Detect
  author: MaStErCho
  severity: medium
  reference:
    - http://compalex.net/
  metadata:
    verified: true
    max-request: 15
    shodan-query: title:"COMPALEX"
  tags: tech,php,compalex,sql,panel,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - '{{BaseURL}}/{{paths}}/'

    payloads:
      paths:
        - 'db'
        - 'sql'
        - 'compalex'
        - '_db'
        - 'dbdiff'

    stop-at-first-match: true
    host-redirects: true
    max-redirects: 3
    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>COMPALEX"
          - "<h1>Compalex"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100900599772a1de18659c0876ace1b91d811d02e47ff3aa822645deff6134a22ad022026bab969b4e137e81231a2e805ad5a10531f0eac9557f8870f4477ec796eee8c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_compalex-panel-detect-compalex-panel-detect.yaml`](../../pocs/2025/2025_compalex-panel-detect-compalex-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/compalex-panel-detect.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/compalex-panel-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/15624
- https://github.com/projectdiscovery/nuclei-templates/issues/11244
