---
title: 'anteon-dashboard-unauth: Anteon Dashboard - Unauthenticated'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Anteon Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/anteon-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/UOnVn08BHp_h1fyR2Tcp0z8-09wBAzIFxc7NROVjkpmcObz4MA25JbUY1wiTK6RPEF4Haf4sSgtmjUmssdRmruJhimV3Lw
references:
- https://pentest-tools.com/vulnerabilities-exploits/anteon-dashboard-unauthenticated_26997
- https://cve.imfht.com/poc_detail/d08cbe573e42bb1b30092ed8ff00c57bdfb427e6
- https://s4e.io/tools/anteon-unauthenticated-access-detection-scanner
- https://getanteon.com/docs/getting-started/dashboard/
- https://github.com/getanteon/anteon
---

# anteon-dashboard-unauth: Anteon Dashboard - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UOnVn08BHp_h1fyR2Tcp0z8-09wBAzIFxc7NROVjkpmcObz4MA25JbUY1wiTK6RPEF4Haf4sSgtmjUmssdRmruJhimV3Lw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Anteon Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Anteon Dashboard was found to be accessible via the /dashboard endpoint without authentication.This exposure may allow unauthorized users to gain insights into internal services, configurations, or sensitive operational data depending on the permissions and features enabled on the dashboard.

## PoC

```yaml
id: anteon-dashboard-unauth

info:
  name: Anteon Dashboard - Unauthenticated
  author: DhiyaneshDk
  severity: medium
  description: |
    The Anteon Dashboard was found to be accessible via the /dashboard endpoint without authentication.This exposure may allow unauthorized users to gain insights into internal services, configurations, or sensitive operational data depending on the permissions and features enabled on the dashboard.
  impact: |
    Unauthorized access to the dashboard can lead to information disclosure, configuration leaks, or even administrative control depending on the level of access the endpoint provides.
  metadata:
    verified: true
    max-request: 1
    fofa-query: title="Anteon:"
  tags: anteon,misconfig,dashboard,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/dashboard"

    matchers:
      - type: dsl
        dsl:
          - "contains_all(body, 'Anteon','Monitoring Solution')"
          - "status_code == 200"
        condition: and
# digest: 4b0a00483046022100e01a7a532cdf5327cf358bdbe73f77133ff67f3da632392cd26ea5a38b46a330022100ef248bb2705c7da5fac6cb8b6f0b13e16bd465470abef5a36b8f9c2d7d89d5f3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_anteon-dashboard-unauth-anteon-dashboard-unauthenticated.yaml`](../../pocs/2025/2025_anteon-dashboard-unauth-anteon-dashboard-unauthenticated.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/anteon-dashboard-unauth.yaml
- https://pentest-tools.com/vulnerabilities-exploits/anteon-dashboard-unauthenticated_26997
- https://cve.imfht.com/poc_detail/d08cbe573e42bb1b30092ed8ff00c57bdfb427e6
- https://s4e.io/tools/anteon-unauthenticated-access-detection-scanner
- https://getanteon.com/docs/getting-started/dashboard/
- https://github.com/getanteon/anteon
