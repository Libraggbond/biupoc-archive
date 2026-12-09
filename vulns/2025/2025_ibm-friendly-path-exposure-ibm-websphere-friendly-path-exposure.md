---
title: 'ibm-friendly-path-exposure: IBM Websphere Friendly Path Exposure'
cve: ''
severity: 中危
type: ''
vendor: ibm
product: IBM Websphere
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ibm-friendly-path-exposure.yaml
biupoc_url: https://poc.biu.life/ti/L1pB0Crafolhtz-3gzSRHvAfEYlre7Qmy-DUEHzElIPY-yfbrb61djG_R5rOYZLqOinFQPoYBcBXL9A7O-cZw9VotGcAC6XCvDSPy4g
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ibm-friendly-path-exposure.yaml
- https://github.com/clarkvoss/Nuclei-Templates/blob/main/IBM-Signup-Exposure.yaml
- https://clarkvoss.medium.com/how-to-...
---

# ibm-friendly-path-exposure: IBM Websphere Friendly Path Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/L1pB0Crafolhtz-3gzSRHvAfEYlre7Qmy-DUEHzElIPY-yfbrb61djG_R5rOYZLqOinFQPoYBcBXL9A7O-cZw9VotGcAC6XCvDSPy4g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：IBM Websphere
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Finds friendly path exposed that can be used to access signup page and create new user accounts.

## PoC

```yaml
id: ibm-friendly-path-exposure

info:
  name: IBM Websphere Friendly Path Exposure
  author: clarkvoss
  severity: medium
  description: Finds friendly path exposed that can be used to access signup page and create new user accounts.
  reference:
    - https://clarkvoss.medium.com/how-to-harpon-big-blue-c163722638d8
  classification:
    cpe: cpe:2.3:a:ibm:websphere_portal:*:*:*:*:*:*:*:*
  metadata:
    max-request: 5
    vendor: ibm
    product: websphere_portal
    shodan-query: http.html:"IBM WebSphere Portal"
  tags: ibm,exposure,websphere,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wps/portal/client/welcome/!ut/p/z1/04_Sj9CPykssy0xPLMnMz0vMAfIjo8ziHd3DQgMNnM3N_M1DjA08PX0NgoNcnQwt3Ez1wwkpiAJKG-AAjgb6BbmhigBypoQ7/dz/d5/L2dBISEvZ0FBIS9nQSEh/?uri=nm:oid:Z6_00000000000000A0BR2B300GG2"
      - "{{BaseURL}}/wps/portal/!ut/p/z1/04_Sj9CPykssy0xPLMnMz0vMAfIjo8ziHd3DQgMNnM3N_M1DjA08PX0NgoNcnQwt3Ez1wwkpiAJKG-AAjgb6BbmhigBypoQ7/dz/d5/L2dBISEvZ0FBIS9nQSEh/?uri=nm:oid:Z6_00000000000000A0BR2B300GG2"
      - "{{BaseURL}}/wps/portal/!ut/p/z1/04_Sj9CPykssy0xPLMnMz0vMAfIjo8ziDVCAo4FTkJGTsYGBu7uRfjhYgaN7WGiggbO5mb95iLGBp6evQXCQq5OhhZupfhSGfmSToPrxWEBQfxRYSYCHh5mHoYWBj7-RL1DC1y3M2NXCx9jA3RiqAI8ZBbmhEQaZjooABQv7ag!!/dz/d5/L2dBISEvZ0FBIS9nQSEh/dz/d5/L0lJSkdKSUtVSklKQ2dwUkNncFJBL29Od3dBQUFZUUFBRUl3UWxDVTVBQUdNSUtTcEtGTFJ0R0ZvIS80TmxFTklVTVFuRmR1WXBNaFFUVWs1Q2ltcHBBL1o2XzAwMDAwMDAwMDAwMDAwQTBCUjJCMzAwR1YwL1o3XzAwMDAwMDAwMDAwMDAwQTBCUjJCMzAwSU8wL25vcm1hbC9PQ04vWjZfMDAwMDAwMDAwMDAwMDBBMEJSMkIzMDBHRzIvYW8vdGht/#Z7_00000000000000A0BR2B300IO0"
      - "{{BaseURL}}/wps/portal/!ut/p/z1/04_Sj9CPykssy0xPLMnMz0vMAfIjo8ziDVCAo4FTkJGTsYGBu7uRfjhYgaN7WGiggbO5mb95iLGBp6evQXCQq5OhhZupfhSGfmSToPrxWEBAf0FuaCgAb7VcBA!!/dz/d5/L2dBISEvZ0FBIS9nQSEh/dz/d5/L0lJSkdKSUtVSklKQ2dwUkNncFJBL29Od3dBQUFZUUFBRUl3UWxDVTVBQUdNSUtTcEtGTFJ0R0ZvIS80TmxFTklVTVFuRmR1WXBNaFFUVWs1Q2ltcHBBL1o2XzAwMDAwMDAwMDAwMDAwQTBCUjJCMzAwR1YwL1o3XzAwMDAwMDAwMDAwMDAwQTBCUjJCMzAwSU8wL25vcm1hbC9PQ04vWjZfMDAwMDAwMDAwMDAwMDBBMEJSMkIzMDBHRzIvYW8vdGht/#Z7_00000000000000A0BR2B300IO0"
      - "{{BaseURL}}/wps/portal/!ut/p/z1/pZHBDoIwDIYfqZVF4DoIEg5KBEHWi9mBIAnbjCEefHqH8SARJNGe2qRf_78tEFRAWt7aRvat0bKztSD3hKPgGGROwBDjEuH4bOBxWewx9NzUOzBMki3mWRSs_M0a6IN_n_Ti5wRiZ4Kf0J9r8PEXfmTwL_0Sl_YXlvfm-CRFKLS5KvuJHAgoDXeL9wKSBkR_VkPa6QZEra1N-rrJcKglqxdV2KjuEVM-czP-AKyJL-g!/dz/d5/L2dBISEvZ0FBIS9nQSEh/#Z7_00000000000000A0BR2B300IO0"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Friendly path"
          - "IBM WebSphere Portal"
        part: body

      - type: word
        words:
          - "text/html"
        part: header

      - type: status
        status:
          - 200

      - type: regex
        part: header
        regex:
          - "Content-Location: .+"
        negative: true
# digest: 4a0a0047304502201606b49b4e6c0361488f87ade6121dd0b9a282c4b1bca2b9c42169c5305d65c2022100f35448ced070896bc191d0e1a01600ecdab66ed96143c0dec77b4b9191731393:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ibm-friendly-path-exposure-ibm-websphere-friendly-path-exposure.yaml`](../../pocs/2025/2025_ibm-friendly-path-exposure-ibm-websphere-friendly-path-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ibm-friendly-path-exposure.yaml
- https://github.com/clarkvoss/Nuclei-Templates/blob/main/IBM-Signup-Exposure.yaml
- https://clarkvoss.medium.com/how-to-...
