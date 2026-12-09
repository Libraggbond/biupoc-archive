---
title: 'tcpconfig: Rockwell Automation TCP/IP Configuration Information - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: tcpconfig
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tcpconfig.yaml
biupoc_url: https://poc.biu.life/ti/8EViJfrSkdO9pDUIy3oTjWrAP7feEzW2YBvbWIDBjn2rsIxS6eve1SmEUVQXZM-w6EgjSAsbSg9pcQtL3dLD9m2UgXSqSPFdYF0S1b14AKmbGIVK
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tcpconfig.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.1.0
- https://literature.rockwellautomation.com/idc/groups/literature/documents/um/enet-um006_-en-p.pdf
---

# tcpconfig: Rockwell Automation TCP/IP Configuration Information - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8EViJfrSkdO9pDUIy3oTjWrAP7feEzW2YBvbWIDBjn2rsIxS6eve1SmEUVQXZM-w6EgjSAsbSg9pcQtL3dLD9m2UgXSqSPFdYF0S1b14AKmbGIVK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：tcpconfig
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

TCP/IP configuration information was detected.

## PoC

```yaml
id: tcpconfig

info:
  name: Rockwell Automation TCP/IP Configuration Information - Detect
  author: dhiyaneshDK
  severity: medium
  description: TCP/IP configuration information was detected.
  reference:
    - https://www.rockwellautomation.com/
    - https://www.exploit-db.com/ghdb/6782
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,edb,logs,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/tcpconfig.html"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "TCP/IP Configuration"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f7c16205756696124c5cbd703649f64abe1ab9036fd3fc0a5cfaf60434e86d42022100da9547770b7a8847d12955a997d3318ab62b14985d264dd36b42efaad85554b3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tcpconfig-rockwell-automation-tcp-ip-configuration-information-detect.yaml`](../../pocs/2025/2025_tcpconfig-rockwell-automation-tcp-ip-configuration-information-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tcpconfig.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.1.0
- https://literature.rockwellautomation.com/idc/groups/literature/documents/um/enet-um006_-en-p.pdf
