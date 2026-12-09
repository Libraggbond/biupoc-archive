---
title: 'tailon-panel: Tailon Panel - Detect'
cve: ''
severity: ''
type: ''
vendor: ''
product: Tailon Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/tailon-panel.yaml
biupoc_url: https://poc.biu.life/ti/Hb2rU0VGSBVtR_7IWgeTx8I_UlKN-He1snpFBypY21IA7qss6_gUzwzZnqPZ152vgRQ64G0
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/tailon-panel.yaml
- https://github.com/gvalkov/tailon
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/tailon-panel.yaml
---

# tailon-panel: Tailon Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hb2rU0VGSBVtR_7IWgeTx8I_UlKN-He1snpFBypY21IA7qss6_gUzwzZnqPZ152vgRQ64G0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Tailon Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: tailon-panel

info:
  name: Tailon Panel - Detect
  author: ritikchaddha
  severity: unknown
  reference:
    - https://github.com/gvalkov/tailon
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"tailon"
  tags: panel,tailon,detect,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Tailon'
          - 'class="tailon-dark'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fb20d38f1566e9ed5d49a54c8ff071d5a377e9dd2ddb56eedd64ca8d00d3b63002202c644d8ed44c519238e0c2f677023d0d3b2d1b886e3f9a8ff5ca69fc8712daa7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tailon-panel-tailon-panel-detect.yaml`](../../pocs/2025/2025_tailon-panel-tailon-panel-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/tailon-panel.yaml
- https://github.com/gvalkov/tailon
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/tailon-panel.yaml
