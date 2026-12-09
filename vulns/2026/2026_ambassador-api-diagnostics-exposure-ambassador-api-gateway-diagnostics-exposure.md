---
title: 'ambassador-api-diagnostics-exposure: Ambassador API Gateway Diagnostics - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Ambassador API Gateway
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/ambassador-api-diagnostics-exposure.yaml
biupoc_url: https://poc.biu.life/ti/DCw4kQ5WkBvucJnG_zW9MdRFfAyjQzPRAe7aTTfPFUg4oIzgRcdllXGwchK9d92AIPUlzvSZd-c4qsKAGOu5lKZGiDoY6GAuF3VuT01yN21wg2xwFDY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/ambassador-api-diagnostics-exposure.yaml
- https://s4e.io/tools/ambassador-api-gateway-diagnostics-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/ambassador-api-gateway-diagnostics-exposure_28321
- https://cve.imfht.com/poc_detail/acc24e3a253aa8bfb71d14fb8894ef8c4d790d14
- https://github.com/projectdiscovery/nuclei-templates/releases
---

# ambassador-api-diagnostics-exposure: Ambassador API Gateway Diagnostics - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DCw4kQ5WkBvucJnG_zW9MdRFfAyjQzPRAe7aTTfPFUg4oIzgRcdllXGwchK9d92AIPUlzvSZd-c4qsKAGOu5lKZGiDoY6GAuF3VuT01yN21wg2xwFDY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Ambassador API Gateway
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected Ambassador API Gateway diagnostics portal, revealing service mappings, API endpoints, routing configurations, and internal cluster information.

## PoC

```yaml
id: ambassador-api-diagnostics-exposure

info:
  name: Ambassador API Gateway Diagnostics - Exposure
  author: 0x_Akoko
  severity: medium
  description: |
    Detected Ambassador API Gateway diagnostics portal, revealing service mappings, API endpoints, routing configurations, and internal cluster information.
  reference:
    - https://www.getambassador.io/docs/edge-stack/latest/
    - https://www.getambassador.io/docs/edge-stack/latest/topics/running/diagnostics/
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Ambassador Diagnostic Overview"
    fofa-query: title="Ambassador Diagnostic Overview"
  tags: exposure,ambassador,api,gateway,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ambassador/v0/diag/"

    matchers:
      - type: dsl
        dsl:
          - status_code == 200
          - contains_all(body, "Ambassador Diagnostic Overview", "Ambassador version")
          - contains_any(body, "Cluster ID", "Ambassador Route Table", "Ambassador namespace")
        condition: and
# digest: 4a0a00473045022100e888c88d8e179698c4c6912463679b4d0992bd8b1cdcd03607cc8a837a5c502302206ef0ca9309c8d6a28d473e8f859b7cfed34e2d4d81fd3f1672d5a67c625ce2c9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_ambassador-api-diagnostics-exposure-ambassador-api-gateway-diagnostics-exposure.yaml`](../../pocs/2026/2026_ambassador-api-diagnostics-exposure-ambassador-api-gateway-diagnostics-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/ambassador-api-diagnostics-exposure.yaml
- https://s4e.io/tools/ambassador-api-gateway-diagnostics-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/ambassador-api-gateway-diagnostics-exposure_28321
- https://cve.imfht.com/poc_detail/acc24e3a253aa8bfb71d14fb8894ef8c4d790d14
- https://github.com/projectdiscovery/nuclei-templates/releases
