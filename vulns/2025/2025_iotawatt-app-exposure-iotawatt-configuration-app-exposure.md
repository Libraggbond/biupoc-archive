---
title: 'iotawatt-app-exposure: IoTaWatt Configuration App Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: IoTAWATT-APP-EXPOSURE
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/iotawatt-app-exposure.yaml
biupoc_url: https://poc.biu.life/ti/6ti-hIBwyJZbqdoF2lWgvMIgbdC3jvV--mcSJ-1gJ2zsw3yKxqZLfQZ9t8vfaHDgk52qYdmqupYXIUbuoWdO_0m3H9G0gIWgvxzEMQ
references:
- https://docs.escape.tech/documentation/reference/vulnerabilities/iotawatt_app_exposure/
- https://s4e.io/tools/iotawatt-configuration-app-detection-scanner
- https://community.iotawatt.com/uploads/short-url/cKice9c8QYrvhDYvlHPPIYO1lvw.htm
- https://docs.iotawatt.com/en/master/devConfig.html
- https://community.iotawatt.com/uploads/short-url/8WofyKY2zoQfb7WGDZkXGqWbABV.htm
- https://docs.iotawatt.com/en/master/passConfig.html
- https://iotawatt.com/
---

# iotawatt-app-exposure: IoTaWatt Configuration App Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6ti-hIBwyJZbqdoF2lWgvMIgbdC3jvV--mcSJ-1gJ2zsw3yKxqZLfQZ9t8vfaHDgk52qYdmqupYXIUbuoWdO_0m3H9G0gIWgvxzEMQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：IoTAWATT-APP-EXPOSURE
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An IoTaWatt configuration app was discovered. Unauthenticated access to an IoTaWatt energy monitor could give a malicious attacker the means to upload to any of several third-party energy websites/database.

## PoC

```yaml
id: iotawatt-app-exposure

info:
  name: IoTaWatt Configuration App Exposure
  author: pussycat0x
  severity: high
  description: An IoTaWatt configuration app was discovered. Unauthenticated access to an IoTaWatt energy monitor could give a malicious attacker the means to upload to any of several third-party energy websites/database.
  reference:
    - https://docs.iotawatt.com/en/master/passConfig.html
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:L/A:L
    cvss-score: 8.3
    cwe-id: CWE-522
  metadata:
    max-request: 1
    fofa-query: app="IoTaWatt-Configuration-app"
  tags: iot,exposure,vuln,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<h3>Configure IoTaWatt Device</h3>'
          - '<title>IoTaWatt Configuration app</title>'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022002c8bd62b33f665041d4b29ef36f977bc1ccbed7ee0e01208e904050310a13d7022100bee844ec58d8b2819608c3e3741ffdcbacce61e7711629634ead102b5a455c07:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iotawatt-app-exposure-iotawatt-configuration-app-exposure.yaml`](../../pocs/2025/2025_iotawatt-app-exposure-iotawatt-configuration-app-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/iotawatt-app-exposure.yaml
- https://docs.escape.tech/documentation/reference/vulnerabilities/iotawatt_app_exposure/
- https://s4e.io/tools/iotawatt-configuration-app-detection-scanner
- https://community.iotawatt.com/uploads/short-url/cKice9c8QYrvhDYvlHPPIYO1lvw.htm
- https://docs.iotawatt.com/en/master/devConfig.html
- https://community.iotawatt.com/uploads/short-url/8WofyKY2zoQfb7WGDZkXGqWbABV.htm
- https://docs.iotawatt.com/en/master/passConfig.html
- https://iotawatt.com/
