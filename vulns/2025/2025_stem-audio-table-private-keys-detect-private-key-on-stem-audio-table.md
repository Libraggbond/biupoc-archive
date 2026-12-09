---
title: 'stem-audio-table-private-keys: Detect Private Key on STEM Audio Table'
cve: ''
severity: 高危
type: ''
vendor: ''
product: STEM Audio Table
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/stem-audio-table-private-keys.yaml
biupoc_url: https://poc.biu.life/ti/CLw_X1gD3BltEDzgSCmzkMPy9cKoKqwPdAw3YwQpP59H56tGBpudRvCXGF3tU-C1fWYQTvluKRxpgdxarGW-RfHaF9zrtStFX8W8_zW7p2bFZ5LejA
references:
- https://s4e.io/tools/detect-private-key-on-stem-audio-table
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
---

# stem-audio-table-private-keys: Detect Private Key on STEM Audio Table

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CLw_X1gD3BltEDzgSCmzkMPy9cKoKqwPdAw3YwQpP59H56tGBpudRvCXGF3tU-C1fWYQTvluKRxpgdxarGW-RfHaF9zrtStFX8W8_zW7p2bFZ5LejA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：STEM Audio Table
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Private Key on STEM audio table was detected.

## PoC

```yaml
id: stem-audio-table-private-keys

info:
  name: Detect Private Key on STEM Audio Table
  author: gy741
  severity: high
  description: Private Key on STEM audio table was detected.
  reference:
    - https://blog.grimm-co.com/2021/06/the-walls-have-ears.html
  metadata:
    max-request: 1
  tags: stem,config,exposure,iot,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/cgi-bin/privatekey.pem"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "BEGIN RSA PRIVATE KEY"

      - type: status
        status:
          - 200

      - type: dsl
        dsl:
          - '!contains(tolower(body), "<html")'
# digest: 4b0a00483046022100d56bf376dc894edaac0f530e33ff578a491b9585f04c1a3ba377c6c1e0ea51a8022100f1085f247c120cee9b248d6af8dff0c8494d604c34f0721bf66690f597145a17:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_stem-audio-table-private-keys-detect-private-key-on-stem-audio-table.yaml`](../../pocs/2025/2025_stem-audio-table-private-keys-detect-private-key-on-stem-audio-table.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/stem-audio-table-private-keys.yaml
- https://s4e.io/tools/detect-private-key-on-stem-audio-table
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
