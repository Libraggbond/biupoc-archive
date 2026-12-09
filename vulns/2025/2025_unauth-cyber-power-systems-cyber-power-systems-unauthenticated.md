---
title: 'unauth-cyber-power-systems: Cyber Power Systems - Unauthenticated'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Cyber Power Systems
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-cyber-power-systems.yaml
biupoc_url: https://poc.biu.life/ti/tu88da6zevpOfdtCBJiMkN5Kd37ZKWluQ5btrJ6g8QFhG7J9cMqVa3VxC-adyhFnrjyNaphaGclRaJ4aaC0kxPygarlPq9QBkbtg3Q
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/projectdiscovery/nuclei-templates/releases
---

# unauth-cyber-power-systems: Cyber Power Systems - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tu88da6zevpOfdtCBJiMkN5Kd37ZKWluQ5btrJ6g8QFhG7J9cMqVa3VxC-adyhFnrjyNaphaGclRaJ4aaC0kxPygarlPq9QBkbtg3Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Cyber Power Systems
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects unauthenticated access to Cyber Power Systems, which could lead to unauthorized control or information disclosure.

## PoC

```yaml
id: unauth-cyber-power-systems

info:
  name: Cyber Power Systems - Unauthenticated
  author: DhiyaneshDK
  severity: high
  description: |
    Detects unauthenticated access to Cyber Power Systems, which could lead to unauthorized control or information disclosure.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"<title>PDNU</title>"
  tags: unauth,cyber-power,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/#/devices"

    host-redirects: true
    max-redirects: 2
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>PDNU</title>"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d04f09e810f19f7154d5a9479535e7d0135c84a3e25ff48626c425f9fdfd001f022100dcf585edba59f200c82e965064cde75aab00455ea61ea5f8858fbcdd94991a19:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-cyber-power-systems-cyber-power-systems-unauthenticated.yaml`](../../pocs/2025/2025_unauth-cyber-power-systems-cyber-power-systems-unauthenticated.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-cyber-power-systems.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/projectdiscovery/nuclei-templates/releases
