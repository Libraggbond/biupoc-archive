---
title: 'iot-vdme-simulator: IoT vDME Simulator Panel - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: iot-vdme-simulator
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/iot-vdme-simulator.yaml
biupoc_url: https://poc.biu.life/ti/gEkBZZVf8EiH19QIYdgYYlTCG3c8XIRtG457rQJl-GX_Xo1_U1vP1lLtin70DvfYzX5EHinmommJnTp3XJab3bqKTEkSeO0
references:
- https://s4e.io/tools/iot-vdme-simulator-panel-security-misconfiguration-scanner
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/nullfuzz-pentest/shodan-dorks
---

# iot-vdme-simulator: IoT vDME Simulator Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gEkBZZVf8EiH19QIYdgYYlTCG3c8XIRtG457rQJl-GX_Xo1_U1vP1lLtin70DvfYzX5EHinmommJnTp3XJab3bqKTEkSeO0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：iot-vdme-simulator
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

loT vDME Simulator panel was detected. Exposure IoT vDME Simulator panel allows anonymous access to create new Items.

## PoC

```yaml
id: iot-vdme-simulator

info:
  name: IoT vDME Simulator Panel - Detect
  author: tess
  severity: medium
  description: |
    loT vDME Simulator panel was detected. Exposure IoT vDME Simulator panel allows anonymous access to create new Items.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 2
    shodan-query: http.title:"IoT vDME Simulator"
  tags: exposure,misconfig,panel,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>IoT vDME Simulator</title>'
          - 'Configuration Repository'
          - 'Current configuration'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a0046304402200101d2d3cb00a4f61528ded594e41034579a9d6bac0ea11ec145e20afa67ffb202203ac61bfbc145cf10dd71d108a7ef9ac9262231956d293b16118938f653ae549c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iot-vdme-simulator-iot-vdme-simulator-panel-detect.yaml`](../../pocs/2025/2025_iot-vdme-simulator-iot-vdme-simulator-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/iot-vdme-simulator.yaml
- https://s4e.io/tools/iot-vdme-simulator-panel-security-misconfiguration-scanner
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/nullfuzz-pentest/shodan-dorks
