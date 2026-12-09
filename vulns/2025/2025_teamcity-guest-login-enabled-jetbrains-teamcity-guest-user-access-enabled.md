---
title: 'teamcity-guest-login-enabled: JetBrains TeamCity - Guest User Access Enabled'
cve: ''
severity: 高危
type: ''
vendor: jetbrains
product: JetBrains TeamCity
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/teamcity/teamcity-guest-login-enabled.yaml
biupoc_url: https://poc.biu.life/ti/Y69kZvvtDyrWH03oxr8GR1rPlEiS_tw3rzkKCTjFjT-UIZ21ofgyIyOgypeCnqNw1LjBh52jGrR7Dtl2ehK0vHw3zTKfJrXfMf1XxC6Ql3wIOKEGH4QKsnFmovo
references:
- https://www.jetbrains.com/help/teamcity/enabling-guest-login.html
- https://www.jetbrains.com/help/teamcity/guest-user.html
- https://www.jetbrains.com/help/teamcity/cloud/enabling-guest-login.html
- https://s4e.io/tools/jetbrains-teamcity-guest-user-access-scanner
- https://github.com/devopshq/teamcity/issues/35
- https://www.jetbrains.com/help/teamcity/configuring-authentication-settings.html
- https://www.scribd.com/document/750003702/nykaa
---

# teamcity-guest-login-enabled: JetBrains TeamCity - Guest User Access Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y69kZvvtDyrWH03oxr8GR1rPlEiS_tw3rzkKCTjFjT-UIZ21ofgyIyOgypeCnqNw1LjBh52jGrR7Dtl2ehK0vHw3zTKfJrXfMf1XxC6Ql3wIOKEGH4QKsnFmovo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：JetBrains TeamCity
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

TeamCity provides the ability to turn on the guest login allowing anonymous access to the TeamCity UI.

## PoC

```yaml
id: teamcity-guest-login-enabled

info:
  name: JetBrains TeamCity - Guest User Access Enabled
  author: Ph33r
  severity: high
  description: |
    TeamCity provides the ability to turn on the guest login allowing anonymous access to the TeamCity UI.
  reference:
    - https://ph33r.medium.com/misconfig-in-teamcity-panel-lead-to-auth-bypass-in-apache-org-exploit-146f6a1a4e2b
    - https://www.jetbrains.com/help/teamcity/guest-user.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 7.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:jetbrains:teamcity:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.component:"TeamCity"
    product: teamcity
    vendor: jetbrains
  tags: misconfig,teamcity,jetbrains,vuln

http:
  - raw:
      - |
        GET /guestLogin.html?guest=1 HTTP/1.1
        Host: {{Hostname}}

    matchers-condition: and
    matchers:
      - type: word
        part: header
        words:
          - 'Location: /overview.html'
          - 'TCSESSIONID='
        condition: and

      - type: status
        status:
          - 302
# digest: 4b0a00483046022100ec113870575d05f190f1dabee1be4b9e1129b41ffa240467072b7f74900523eb022100995ec72ffb22e84671720568ab327c08559237da6bada1e1e83736b0185178ca:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_teamcity-guest-login-enabled-jetbrains-teamcity-guest-user-access-enabled.yaml`](../../pocs/2025/2025_teamcity-guest-login-enabled-jetbrains-teamcity-guest-user-access-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/teamcity/teamcity-guest-login-enabled.yaml
- https://www.jetbrains.com/help/teamcity/enabling-guest-login.html
- https://www.jetbrains.com/help/teamcity/guest-user.html
- https://www.jetbrains.com/help/teamcity/cloud/enabling-guest-login.html
- https://s4e.io/tools/jetbrains-teamcity-guest-user-access-scanner
- https://github.com/devopshq/teamcity/issues/35
- https://www.jetbrains.com/help/teamcity/configuring-authentication-settings.html
- https://www.scribd.com/document/750003702/nykaa
