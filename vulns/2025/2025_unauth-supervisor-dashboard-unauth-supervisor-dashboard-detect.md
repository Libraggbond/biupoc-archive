---
title: 'unauth-supervisor-dashboard: Unauth Supervisor Dashboard - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Unauth Supervisor Dashboard
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-supervisor-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/goaiFPqhcwbvPWwwJSWi0A0ltRQSK8mAlf6bMMOkXXttJRDi2Fc8aLu_QGJz2mc5aVeYJq2-kY3LIia-b1BHxZq7yVZfHxal
references:
- https://pentest-tools.com/vulnerabilities-exploits/unauth-supervisor-dashboard_28212
- https://s4e.io/tools/unauth-supervisor-dashboard-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-28
- https://cve.imfht.com/poc_detail/2782c790d8461e1db927055c449a5ab73b691762
---

# unauth-supervisor-dashboard: Unauth Supervisor Dashboard - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/goaiFPqhcwbvPWwwJSWi0A0ltRQSK8mAlf6bMMOkXXttJRDi2Fc8aLu_QGJz2mc5aVeYJq2-kY3LIia-b1BHxZq7yVZfHxal) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Unauth Supervisor Dashboard
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Supervisor Dashboard was detected and appeared to be accessible without authentication.

## PoC

```yaml
id: unauth-supervisor-dashboard

info:
  name: Unauth Supervisor Dashboard - Detect
  author: DhiyaneshDk
  severity: high
  description: |
    Supervisor Dashboard was detected and appeared to be accessible without authentication.
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Supervisor Status"
  tags: supervisor,misconfig,unauth,dashboard,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "Supervisor Status","State","Action")'
          - 'status_code == 200'
        condition: and
# digest: 490a004630440220749eddd13d8c4eba8cca793cf4958d28147c55dacf93dc1aa5df66e8301ff3ed0220171d0b5aaea6d878eae25d3067343d7720547483144ecf3a44878023e3da84e6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-supervisor-dashboard-unauth-supervisor-dashboard-detect.yaml`](../../pocs/2025/2025_unauth-supervisor-dashboard-unauth-supervisor-dashboard-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-supervisor-dashboard.yaml
- https://pentest-tools.com/vulnerabilities-exploits/unauth-supervisor-dashboard_28212
- https://s4e.io/tools/unauth-supervisor-dashboard-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-28
- https://cve.imfht.com/poc_detail/2782c790d8461e1db927055c449a5ab73b691762
