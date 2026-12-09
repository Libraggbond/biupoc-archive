---
title: 'espeasy-mega-exposure: ESPEasy Mega Panel Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: espeasy mega exposure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/espeasy-mega-exposure.yaml
biupoc_url: https://poc.biu.life/ti/-NV2j0BoT1ITeFuak_Ojn_70U24O2HkcnGmN_V1OyvMAloO9PTwxShkYpwpr2P4FDNdG-fabvekZ72NTQtksKJy9
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/letscontrolit/ESPEasy
- https://espeasy.readthedocs.io/
- https://www.letscontrolit.com/wiki/index.php/ESPEasyMega
- https://github.com/letscontrolit/ESPEasy/releases
---

# espeasy-mega-exposure: ESPEasy Mega Panel Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-NV2j0BoT1ITeFuak_Ojn_70U24O2HkcnGmN_V1OyvMAloO9PTwxShkYpwpr2P4FDNdG-fabvekZ72NTQtksKJy9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：espeasy mega exposure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ESPEasy Mega Panel is exposed.

## PoC

```yaml
id: espeasy-mega-exposure

info:
  name: ESPEasy Mega Panel Exposure
  author: ritikchaddha
  severity: high
  description: ESPEasy Mega Panel is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.html:"ESP Easy Mega"
  tags: misconfig,espeasy,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "ESP Easy Mega:"
          - "Config"
          - "Tools"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100c57db12053d8b1a4ff976785f9d1b6015ef7c71779cef5b4bc70543afcc8eac0022100c2d9b71032b8be04dcf98191931338726b20177ae448e443276b0521bd729b2c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_espeasy-mega-exposure-espeasy-mega-panel-exposure.yaml`](../../pocs/2025/2025_espeasy-mega-exposure-espeasy-mega-panel-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/espeasy-mega-exposure.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/letscontrolit/ESPEasy
- https://espeasy.readthedocs.io/
- https://www.letscontrolit.com/wiki/index.php/ESPEasyMega
- https://github.com/letscontrolit/ESPEasy/releases
