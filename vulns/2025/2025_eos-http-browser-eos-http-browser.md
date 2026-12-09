---
title: 'eos-http-browser: EOS HTTP Browser'
cve: ''
severity: 中危
type: ''
vendor: ''
product: EOS HTTP Browser
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/eos-http-browser.yaml
biupoc_url: https://poc.biu.life/ti/x0U_Ic-w7gcldc5LnovV493B-Keo2OGr4myiHKhqlMQKCKiJx_Cn_A2opH9l2WT6AbLrIxLy
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/eos-http-browser.yaml
- https://s4e.io/tools/eos-http-browser-panel-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/eos-http-browser.yaml
---

# eos-http-browser: EOS HTTP Browser

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x0U_Ic-w7gcldc5LnovV493B-Keo2OGr4myiHKhqlMQKCKiJx_Cn_A2opH9l2WT6AbLrIxLy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：EOS HTTP Browser
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: eos-http-browser

info:
  name: EOS HTTP Browser
  author: DhiyaneshDk
  severity: medium
  reference:
    - https://www.facebook.com/photo/?fbid=634930085344181&set=pcb.634929508677572
  metadata:
    verified: true
    max-request: 2
    shodan-query: title:"EOS HTTP Browser"
  tags: exposure,eos,httpbrowser,panel,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/eos/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'STAT TEST'

      - type: status
        status:
          - 200
# digest: 490a00463044022058db5fb4a681a5a81337989da0d07b8e05350eaa5fe8971909a198318f71741e0220441ab998d22c6f27044351f3479b06963fcec743c6c18fb2e37ff16d03daf1c0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eos-http-browser-eos-http-browser.yaml`](../../pocs/2025/2025_eos-http-browser-eos-http-browser.yaml)


## 参考链接

- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/eos-http-browser.yaml
- https://s4e.io/tools/eos-http-browser-panel-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/eos-http-browser.yaml
