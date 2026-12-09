---
title: 'esphome-dashboard: ESPHome Dashboard Exposure'
cve: ''
severity: 中危
type: ''
vendor: esphome
product: esphome-dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/esphome-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/Q7N0pC3wKL2hZ6BbKInFKrcw1PjEjj67jAo7I-XV8SZyNG89_6vP-WK1hQgJR8y4ns1RwaLc1IVVV9qaww
references:
- https://www.scribd.com/document/750003702/nykaa
- https://esphome.io/guides/security_best_practices/
- https://github.com/esphome/esphome
- https://esphome.io/guides/cli.html#dashboard-command
- https://newscrewdriver.com/2022/02/22/notes-on-running-esphome-dashboard/
- https://cve.imfht.com/detail/CVE-2024-27287
- https://gbhackers.com/esphome-vulnerability/
- https://esphome.io/guides/getting_started_hassio/
- https://github.com/topi314/esphome-dashboard
- https://community.home-assistant.io/t/remote-dashboard-for-esphome/690371
---

# esphome-dashboard: ESPHome Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q7N0pC3wKL2hZ6BbKInFKrcw1PjEjj67jAo7I-XV8SZyNG89_6vP-WK1hQgJR8y4ns1RwaLc1IVVV9qaww) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：esphome-dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ESPHome Dashboard exposes the secrets like wifi password,api keys and internal logs, it also allows users to make changes through the dashboard.

## PoC

```yaml
id: esphome-dashboard

info:
  name: ESPHome Dashboard Exposure
  author: ritikchaddha
  severity: medium
  description: |
    ESPHome Dashboard exposes the secrets like wifi password,api keys and internal logs, it also allows users to make changes through the dashboard.
  classification:
    cpe: cpe:2.3:a:esphome:esphome:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: esphome
    product: esphome
    shodan-query: title:"Dashboard - ESPHome"
  tags: misconfig,esphome,exposure,iot,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Dashboard - ESPHome'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022041c1eeb50157fa5b597f5a9525556c8137e19489fc59b25475a8e88b29e0b9b0022100b4e91c938788df4123bb565ac2431b47b26ec20d676e39a1e68b46e1026a80c4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_esphome-dashboard-esphome-dashboard-exposure.yaml`](../../pocs/2025/2025_esphome-dashboard-esphome-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/esphome-dashboard.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://esphome.io/guides/security_best_practices/
- https://github.com/esphome/esphome
- https://esphome.io/guides/cli.html#dashboard-command
- https://newscrewdriver.com/2022/02/22/notes-on-running-esphome-dashboard/
- https://cve.imfht.com/detail/CVE-2024-27287
- https://gbhackers.com/esphome-vulnerability/
- https://esphome.io/guides/getting_started_hassio/
- https://github.com/topi314/esphome-dashboard
- https://community.home-assistant.io/t/remote-dashboard-for-esphome/690371
