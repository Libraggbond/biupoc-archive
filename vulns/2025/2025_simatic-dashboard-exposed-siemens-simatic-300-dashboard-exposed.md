---
title: 'simatic-dashboard-exposed: Siemens SIMATIC 300 Dashboard - Exposed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Siemens SIMATIC 300 Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/simatic-dashboard-exposed.yaml
biupoc_url: https://poc.biu.life/ti/-mXHrb-RC5B-Ap0byghx88pMyi3aMFzTtyI_QBmB_b_NuuxI7g1NQ2Ffqr7rUfph1n954YnNavBWXmRU1TeABLCu0Ue47a8-akhowE9Y2OU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/simatic-dashboard-exposed.yaml
- https://pentest-tools.com/vulnerabilities-exploits/siemens-simatic-300-dashboard-exposed_27210
- https://s4e.io/tools/siemens-simatic-300-unauth-dashboard-detection-scanner
- https://www.tenable.com/plugins/ot/504311
- https://www.cisa.gov/news-events/ics-advisories/icsa-22-314-02
- https://claroty.com/team82/research/the-race-to-native-code-execution-in-plcs
- https://www.exploit-db.com/exploits/19832
---

# simatic-dashboard-exposed: Siemens SIMATIC 300 Dashboard - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-mXHrb-RC5B-Ap0byghx88pMyi3aMFzTtyI_QBmB_b_NuuxI7g1NQ2Ffqr7rUfph1n954YnNavBWXmRU1TeABLCu0Ue47a8-akhowE9Y2OU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Siemens SIMATIC 300 Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An unauthenticated exposed web interface for Siemens SIMATIC S7-300 was discovered, potentially allowing access without any login credentials.

## PoC

```yaml
id: simatic-dashboard-exposed

info:
  name: Siemens SIMATIC 300 Dashboard - Exposed
  author: Th3l0newolf
  severity: high
  description: |
    An unauthenticated exposed web interface for Siemens SIMATIC S7-300 was discovered, potentially allowing access without any login credentials.
  reference:
    - https://new.siemens.com
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"SIMATIC 300"
  tags: siemens,simatic,plc,scada,iot,misconfig,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/Portal0000.htm"

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - "SIMATIC\\s*300"

      - type: word
        part: body
        words:
          - 'alt="Simatic S7 CP"'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b40f74756bd76bbf3e4b356cee9c29e685ddd7254d3127c63557215b0a4919ff02210098a9ed76840c3cacb268079b807070e41fb44ec1e6d6417fd908412a2c8d61a1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_simatic-dashboard-exposed-siemens-simatic-300-dashboard-exposed.yaml`](../../pocs/2025/2025_simatic-dashboard-exposed-siemens-simatic-300-dashboard-exposed.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/simatic-dashboard-exposed.yaml
- https://pentest-tools.com/vulnerabilities-exploits/siemens-simatic-300-dashboard-exposed_27210
- https://s4e.io/tools/siemens-simatic-300-unauth-dashboard-detection-scanner
- https://www.tenable.com/plugins/ot/504311
- https://www.cisa.gov/news-events/ics-advisories/icsa-22-314-02
- https://claroty.com/team82/research/the-race-to-native-code-execution-in-plcs
- https://www.exploit-db.com/exploits/19832
