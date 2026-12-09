---
title: 'go-pprof-debug: Go pprof Debug Page'
cve: ''
severity: 低危
type: ''
vendor: ''
product: go-pprof-debug
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/go-pprof-debug.yaml
biupoc_url: https://poc.biu.life/ti/IphJ5T3GYGLPdIS3E43Pmigl-t2gjscdY1XX7ginf0hWB1fdf_VE4ipfsHXdKuI1DgX6b_k
references: []
---

# go-pprof-debug: Go pprof Debug Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IphJ5T3GYGLPdIS3E43Pmigl-t2gjscdY1XX7ginf0hWB1fdf_VE4ipfsHXdKuI1DgX6b_k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：go-pprof-debug
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

go pprof debug page was exposed.

## PoC

```yaml
id: go-pprof-debug

info:
  name: Go pprof Debug Page
  author: w8ay
  severity: low
  description: go pprof debug page was exposed.
  metadata:
    max-request: 2
  tags: logs,exposure,go,pprof,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/debug/pprof/heap?debug=1"
      - "{{BaseURL}}/pprof/heap?debug=1"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'heap profile:'
          - 'Alloc'
        condition: and

      - type: word
        words:
          - "text/plain"
        part: header

      - type: status
        status:
          - 200
# digest: 4a0a0047304502203a2796d6b8a0d107864e19c5ec549f39b06b74a86f741382a8f093ec947049b3022100a9d419af3c084f7983a4f946098f4377a542e22ebc7343067e9af228e3873c0b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_go-pprof-debug-go-pprof-debug-page.yaml`](../../pocs/2025/2025_go-pprof-debug-go-pprof-debug-page.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/go-pprof-debug.yaml
- 无
