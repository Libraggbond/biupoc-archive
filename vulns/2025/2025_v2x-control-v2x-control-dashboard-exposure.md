---
title: 'v2x-control: V2X Control - Dashboard Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: v2x-control
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/v2x-control.yaml
biupoc_url: https://poc.biu.life/ti/9liJCG88HaVgGe2bDde2iL9r6xvWf9pRIltydy7mjp9IP8Jad2dfYiYL7X7zkyUHKH_5SFM_zDSCBTSca2ahcw
references:
- https://s4e.io/tools/v2x-control-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
---

# v2x-control: V2X Control - Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9liJCG88HaVgGe2bDde2iL9r6xvWf9pRIltydy7mjp9IP8Jad2dfYiYL7X7zkyUHKH_5SFM_zDSCBTSca2ahcw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：v2x-control
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

V2X Control Dashboard is exposed.

## PoC

```yaml
id: v2x-control

info:
  name: V2X Control - Dashboard Exposure
  author: DhiyaneshDk
  severity: low
  description: V2X Control Dashboard is exposed.
  reference:
    - https://www.facebook.com/photo/?fbid=606940284809828&set=a.467014098802448
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"V2X Control"
  tags: misconfig,exposure,v2x,control,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>V2X control</title>'
          - 'Chemtronics'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a004630440220411c65b622bcf4295982f22e7983aa766c9f8b6167a24a8796c08c06f665b76302205e13160d2df36328944b088dd2e1d7e972ecc51676e49cb4a1943af574a1df44:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_v2x-control-v2x-control-dashboard-exposure.yaml`](../../pocs/2025/2025_v2x-control-v2x-control-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/v2x-control.yaml
- https://s4e.io/tools/v2x-control-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
