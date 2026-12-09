---
title: 'pqube-power-analyzers: PQube 3 Power Analyzers'
cve: ''
severity: 低危
type: ''
vendor: ''
product: PQube 3 Power Analyzers
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/pqube-power-analyzers.yaml
biupoc_url: https://poc.biu.life/ti/0R1ntmJsfcR4x7jrRy4zLastyYMHSum8E4hu03QltgbU4Pr34ecX-JUj4KbQVtXRsjSrnK7uwkAgiOm8
references:
- https://powerside.com/products/power-quality-measurement-solutions/pqube-3-power-analyzers/
- https://aimdynamics.com/pqube-3-power-analyzer-by-powerside
- https://powerside.com/wp-content/uploads/2023/03/PQube-3-Operation-Reference-Manual.pdf
- https://www.youtube.com/watch?v=HpLSzTHsc7k
- https://powerside.com/wp-content/uploads/2023/02/PQube-3-Power-Analyzers.pdf
- https://premium-power.com/energy-solutions/energy-management/pqube/
- https://powerside.com/wp-content/uploads/2023/03/PQube-3-Power-Analyzers-Installation-Manual.pdf
- https://bmisurplus.com/products/psl-pqube-3-power-quality-analyzer/
- https://beving.se/documents/Datablad%20PQube%203%20Beving.pdf
- https://www.youtube.com/watch?v=7CrrwBO3muw
- https://www.cpaltd.net/metering/fixed-meters/pqube/pqube-3-power-analyzer/
- https://powerside.com/wp-content/uploads/2023/02/PQube-3e-Power-Analyzer-Data-Sheet.pdf
- https://smartgridtechnologies.com.au/collections/powerside-pqube-3-series-power-quality-analyzers
- https://www.youtube.com/watch?v=jWn1-wbSCLs
---

# pqube-power-analyzers: PQube 3 Power Analyzers

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0R1ntmJsfcR4x7jrRy4zLastyYMHSum8E4hu03QltgbU4Pr34ecX-JUj4KbQVtXRsjSrnK7uwkAgiOm8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：PQube 3 Power Analyzers
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PQube 3 Power Analyzer panel was detected.

## PoC

```yaml
id: pqube-power-analyzers

info:
  name: PQube 3 Power Analyzers
  author: pussycat0x
  severity: low
  description: PQube 3 Power Analyzer panel was detected.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"PQube 3"
  tags: iot,exposure,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}/status.html'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'PQube 3 Information'
          - 'Power Configuration:'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207287e3cd1f52e4f8794909dc8cade7a161a60440e1c77f7334a327e85669bf4c022100fa534ce19a8710aa7b3d9adf86e49ba9c1b3b5c8c4be1aa75e24fe0ef7990669:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pqube-power-analyzers-pqube-3-power-analyzers.yaml`](../../pocs/2025/2025_pqube-power-analyzers-pqube-3-power-analyzers.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/pqube-power-analyzers.yaml
- https://powerside.com/products/power-quality-measurement-solutions/pqube-3-power-analyzers/
- https://aimdynamics.com/pqube-3-power-analyzer-by-powerside
- https://powerside.com/wp-content/uploads/2023/03/PQube-3-Operation-Reference-Manual.pdf
- https://www.youtube.com/watch?v=HpLSzTHsc7k
- https://powerside.com/wp-content/uploads/2023/02/PQube-3-Power-Analyzers.pdf
- https://premium-power.com/energy-solutions/energy-management/pqube/
- https://powerside.com/wp-content/uploads/2023/03/PQube-3-Power-Analyzers-Installation-Manual.pdf
- https://bmisurplus.com/products/psl-pqube-3-power-quality-analyzer/
- https://beving.se/documents/Datablad%20PQube%203%20Beving.pdf
- https://www.youtube.com/watch?v=7CrrwBO3muw
- https://www.cpaltd.net/metering/fixed-meters/pqube/pqube-3-power-analyzer/
- https://powerside.com/wp-content/uploads/2023/02/PQube-3e-Power-Analyzer-Data-Sheet.pdf
- https://smartgridtechnologies.com.au/collections/powerside-pqube-3-series-power-quality-analyzers
- https://www.youtube.com/watch?v=jWn1-wbSCLs
