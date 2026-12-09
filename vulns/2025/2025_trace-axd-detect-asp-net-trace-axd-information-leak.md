---
title: 'trace-axd-detect: ASP.NET Trace.AXD Information Leak'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ASP.NET
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/trace-axd-detect.yaml
biupoc_url: https://poc.biu.life/ti/nmVp5PJuMPnYHxdCtyDOGozqF84s5SNeE2qxH61TjZwGp-kFP4cMQbN7UJToaE_ldM_y9XyIJKRnn9f2YOV3mxxGEnjfqoBFw6s
references:
- https://docs.stackhawk.com/vulnerabilities/40029/
- https://medium.com/@alihassankhan5560/microsoft-bug-bounty-how-i-found-unrestricted-access-to-trace-axd-734cd3fdddb5
- https://www.acunetix.com/vulnerabilities/web/trace-axd-detected/
- https://checkmarx.com/blog/ericsson-sensitive-data-exposure-via-trace-axd/
- https://www.tenable.com/plugins/was/112352
- https://stackoverflow.com/questions/21535128/browsing-to-trace-axd-shows-server-information-pci-show-stopper
- https://pentest-tools.com/vulnerabilities-exploits/aspnet-traceaxd-exposure_29291
- https://www.invicti.com/web-application-vulnerabilities/asp-net-application-level-tracing-enabled
- https://portswigger.net/kb/issues/00100280_asp-net-tracing-enabled
- https://hackerone.com/reports/519418
---

# trace-axd-detect: ASP.NET Trace.AXD Information Leak

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nmVp5PJuMPnYHxdCtyDOGozqF84s5SNeE2qxH61TjZwGp-kFP4cMQbN7UJToaE_ldM_y9XyIJKRnn9f2YOV3mxxGEnjfqoBFw6s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ASP.NET
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ASP.NET Trace.AXD Information was exposed.

## PoC

```yaml
id: trace-axd-detect

info:
  name: ASP.NET Trace.AXD Information Leak
  author: dhiyaneshDK
  severity: low
  description: ASP.NET Trace.AXD Information was exposed.
  reference:
    - https://www.rapid7.com/db/vulnerabilities/spider-asp-dot-net-trace-axd/
  metadata:
    max-request: 1
  tags: logs,asp,exposure,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/Trace.axd"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<td><h1>Application Trace</h1></td>'

      - type: status
        status:
          - 200
# digest: 490a0046304402206fedea643fc44e3a658bf115d83d1eab8778f9a2daf6d79006fbab71ca2d18f302207c4c1c5219752a79b34aea36c7edd9941285a5563e53846a83eb5ae915b3aa78:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_trace-axd-detect-asp-net-trace-axd-information-leak.yaml`](../../pocs/2025/2025_trace-axd-detect-asp-net-trace-axd-information-leak.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/trace-axd-detect.yaml
- https://docs.stackhawk.com/vulnerabilities/40029/
- https://medium.com/@alihassankhan5560/microsoft-bug-bounty-how-i-found-unrestricted-access-to-trace-axd-734cd3fdddb5
- https://www.acunetix.com/vulnerabilities/web/trace-axd-detected/
- https://checkmarx.com/blog/ericsson-sensitive-data-exposure-via-trace-axd/
- https://www.tenable.com/plugins/was/112352
- https://stackoverflow.com/questions/21535128/browsing-to-trace-axd-shows-server-information-pci-show-stopper
- https://pentest-tools.com/vulnerabilities-exploits/aspnet-traceaxd-exposure_29291
- https://www.invicti.com/web-application-vulnerabilities/asp-net-application-level-tracing-enabled
- https://portswigger.net/kb/issues/00100280_asp-net-tracing-enabled
- https://hackerone.com/reports/519418
