---
title: 'tasmota-config-webui: Tasmota Configuration Exposure'
cve: ''
severity: 中危
type: ''
vendor: tasmota_project
product: tasmotacfgwebui
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tasmota-config-webui.yaml
biupoc_url: https://poc.biu.life/ti/WhNdxYAVsSZvSvNJIAilhXqEOJcBxWsl58eAPe6UcqYlaCLj1r4frFkrmGsvQzPgkdvzGMT4_pExYDu5I16OG6BDMNQ
references:
- https://s4e.io/tools/tasmota-configuration-disclosure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://tasmota.github.io/docs/WebUI/
- https://tasmota.github.io/docs/Securing-your-IoT-from-hacking/
- https://github.com/arendst/Tasmota
---

# tasmota-config-webui: Tasmota Configuration Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WhNdxYAVsSZvSvNJIAilhXqEOJcBxWsl58eAPe6UcqYlaCLj1r4frFkrmGsvQzPgkdvzGMT4_pExYDu5I16OG6BDMNQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：tasmotacfgwebui
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Tasmota configuration is exposed.

## PoC

```yaml
id: tasmota-config-webui

info:
  name: Tasmota Configuration Exposure
  author: ritikchaddha
  severity: medium
  description: Tasmota configuration is exposed.
  reference:
    - https://github.com/arendst/Tasmota
  classification:
    cpe: cpe:2.3:o:tasmota_project:tasmota:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: tasmota_project
    product: tasmota
    shodan-query: title:"Tasmota"
  tags: misconfig,tasmota,exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: or
    matchers:
      - type: word
        part: body
        words:
          - "Firmware"
          - "Tasmota"
        condition: and
        case-insensitive: true

      - type: word
        part: body
        words:
          - "Theo Arends"
          - "<h2>Tasmota</h2>"
        condition: and
        case-insensitive: true

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - "Tasmota ([0-9.]+) "
# digest: 4a0a00473045022100c95c0c5968426dc5a8ab147185d05ec82d3bf848307e7e6c0535ed0b0649fd35022078194650483830dd3ddefd5b068cbe242d10e72925beb4d691c9c81873cdc9c4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tasmota-config-webui-tasmota-configuration-exposure.yaml`](../../pocs/2025/2025_tasmota-config-webui-tasmota-configuration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tasmota-config-webui.yaml
- https://s4e.io/tools/tasmota-configuration-disclosure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://tasmota.github.io/docs/WebUI/
- https://tasmota.github.io/docs/Securing-your-IoT-from-hacking/
- https://github.com/arendst/Tasmota
