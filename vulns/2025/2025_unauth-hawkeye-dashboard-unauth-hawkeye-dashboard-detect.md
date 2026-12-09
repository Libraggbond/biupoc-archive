---
title: 'unauth-hawkeye-dashboard: Unauth Hawkeye Dashboard - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Hawkeye Dashboard
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-hawkeye-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/HTQYCua8u0ly5fb9KXbQGX-dAepE7HaLcnAnc5DM6yDPQlX3YsARJIaGEPm3YnYXxMtj8esnJoVJAw24YXYqqAq_zvVL
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-hawkeye-dashboard.yaml
- https://pentest-tools.com/vulnerabilities-exploits/unauth-hawkeye-dashboard_28195
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://cve.imfht.com/poc_detail/a38668c2182aff6fbe78895f18ba23b2387df121
- https://cve.imfht.com/poc_detail/a38668c2182aff6fbe78895f18ba23b2387df121?lang=en
---

# unauth-hawkeye-dashboard: Unauth Hawkeye Dashboard - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HTQYCua8u0ly5fb9KXbQGX-dAepE7HaLcnAnc5DM6yDPQlX3YsARJIaGEPm3YnYXxMtj8esnJoVJAw24YXYqqAq_zvVL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Hawkeye Dashboard
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Hawkeye Dashboard was detected and appeared to be accessible without authentication.

## PoC

```yaml
id: unauth-hawkeye-dashboard

info:
  name: Unauth Hawkeye Dashboard - Detect
  author: DhiyaneshDk
  severity: high
  description: |
    Hawkeye Dashboard was detected and appeared to be accessible without authentication.
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
  tags: hawkeye,misconfig,unauth,dashboard,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/dashboard"

    matchers:
      - type: dsl
        dsl:
          - 'contains(body, "<title>Data Collector</title>")'
          - 'status_code == 200'
        condition: and
# digest: 490a00463044022076154ad6f51432472d2c15647f241f8a76c27d7f3e7257b0a9c258707613692902207ed9190c0beb98b549fb9237ddb9535b0a959da9bb1dada032456d4ae43c252d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-hawkeye-dashboard-unauth-hawkeye-dashboard-detect.yaml`](../../pocs/2025/2025_unauth-hawkeye-dashboard-unauth-hawkeye-dashboard-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-hawkeye-dashboard.yaml
- https://pentest-tools.com/vulnerabilities-exploits/unauth-hawkeye-dashboard_28195
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://cve.imfht.com/poc_detail/a38668c2182aff6fbe78895f18ba23b2387df121
- https://cve.imfht.com/poc_detail/a38668c2182aff6fbe78895f18ba23b2387df121?lang=en
