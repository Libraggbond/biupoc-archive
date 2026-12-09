---
title: 'elmah-log-file: ELMAH Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: elmah-log-file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/elmah-log-file.yaml
biupoc_url: https://poc.biu.life/ti/Id8RapmBR8roeX1KW9dQGdyU4bDuvz2TCNGgzjXYZ38U1VzJ1hcgpznDeDwdceGoRczPrGPv
references:
- https://www.tenable.com/plugins/was/112425
- https://github.com/rix4uni/custom-nuclei-templates/blob/main/elmah-log-file.yaml
- https://hackerone.com/reports/1139340
- https://www.acunetix.com/vulnerabilities/web/elmah-axd-errorlog-axd-detected/
- https://docs.stackhawk.com/vulnerabilities/40028/
- https://samshadow.medium.com/addressing-sensitive-data-disclosure-in-elmah-a-call-to-action-459765904802
- https://beaglesecurity.com/blog/vulnerability/elmah-axd-disclosure.html
- https://www.troyhunt.com/aspnet-session-hijacking-with-google/
- https://hackerone.com/reports/962753
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/server-side-request-forgery-elmah
---

# elmah-log-file: ELMAH Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Id8RapmBR8roeX1KW9dQGdyU4bDuvz2TCNGgzjXYZ38U1VzJ1hcgpznDeDwdceGoRczPrGPv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：elmah-log-file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ELMAH (Error Logging Modules and Handlers) is an application-wide error logging facility that is completely pluggable. It can be dynamically added to a running ASP.NET web application, or even all ASP.NET web applications on a machine, without any need for re-compilation or re-deployment. In some cases, the logs expose ASPXAUTH cookies allowing to hijack a logged in administrator session.

## PoC

```yaml
id: elmah-log-file

info:
  name: ELMAH Exposure
  author: shine,idealphase
  severity: high
  description: |
    ELMAH (Error Logging Modules and Handlers) is an application-wide error logging facility that is completely pluggable. It can be dynamically added to a running ASP.NET web application, or even all ASP.NET web applications on a machine, without any need for re-compilation or re-deployment. In some cases, the logs expose ASPXAUTH cookies allowing to hijack a logged in administrator session.
  reference:
    - https://code.google.com/archive/p/elmah/
    - https://www.troyhunt.com/aspnet-session-hijacking-with-google/
  metadata:
    verified: true
    max-request: 2
  tags: logs,elmah,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/elmah"
      - "{{BaseURL}}/elmah.axd"

    stop-at-first-match: true
    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Error Log for'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100cf36780ceec41c22f01b495f7d6d807e31eebe99cc12d894c4a905009db937b402207ef9ec45a8b6ebf8f28154e4b86931222a8258798849662910056610aa6fbc13:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_elmah-log-file-elmah-exposure.yaml`](../../pocs/2025/2025_elmah-log-file-elmah-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/elmah-log-file.yaml
- https://www.tenable.com/plugins/was/112425
- https://github.com/rix4uni/custom-nuclei-templates/blob/main/elmah-log-file.yaml
- https://hackerone.com/reports/1139340
- https://www.acunetix.com/vulnerabilities/web/elmah-axd-errorlog-axd-detected/
- https://docs.stackhawk.com/vulnerabilities/40028/
- https://samshadow.medium.com/addressing-sensitive-data-disclosure-in-elmah-a-call-to-action-459765904802
- https://beaglesecurity.com/blog/vulnerability/elmah-axd-disclosure.html
- https://www.troyhunt.com/aspnet-session-hijacking-with-google/
- https://hackerone.com/reports/962753
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/server-side-request-forgery-elmah
