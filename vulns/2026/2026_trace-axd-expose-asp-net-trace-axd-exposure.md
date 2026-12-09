---
title: 'trace-axd-expose: ASP.NET Trace.AXD - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: trace-axd-expose
published: '2026-05-14'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/trace-axd-expose.yaml
biupoc_url: https://poc.biu.life/ti/JKtqJbF15AH2g1H_t96qv8v6ZLmh8P-Is_ca44pkz27wD5wygwVpnaxHyawZ0bYuLQ9st72As0r1rYBq0xhZRBE
references:
- https://pentest-tools.com/vulnerabilities-exploits/aspnet-traceaxd-exposure_29291
- https://medium.com/@alihassankhan5560/microsoft-bug-bounty-how-i-found-unrestricted-access-to-trace-axd-734cd3fdddb5
- https://docs.stackhawk.com/vulnerabilities/40029/
- https://checkmarx.com/blog/ericsson-sensitive-data-exposure-via-trace-axd/
- https://www.tenable.com/plugins/nessus/10993
- https://www.acunetix.com/vulnerabilities/web/trace-axd-detected/
- https://s4e.io/tools/aspnet-traceaxd-exposure-detection-scanner
- https://www.invicti.com/web-application-vulnerabilities/asp-net-application-level-tracing-enabled
- https://portswigger.net/kb/issues/00100280_asp-net-tracing-enabled
- https://beaglesecurity.com/blog/vulnerability/trace-axd-information-disclosure.html
---

# trace-axd-expose: ASP.NET Trace.AXD - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JKtqJbF15AH2g1H_t96qv8v6ZLmh8P-Is_ca44pkz27wD5wygwVpnaxHyawZ0bYuLQ9st72As0r1rYBq0xhZRBE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：trace-axd-expose
- **收录日期**：2026-05-14
- **PoC 状态**：Public

## 描述

ASP.NET Trace.AXD information was exposed.

## PoC

```yaml
id: trace-axd-expose

info:
  name: ASP.NET Trace.AXD - Exposure
  author: dhiyaneshDK
  severity: low
  description: ASP.NET Trace.AXD information was exposed.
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
          - '<title>Trace Error</title>'
        condition: or

      - type: word
        words:
          - 'The current trace settings prevent trace.axd from being viewed'
        negative: true

      - type: status
        status:
          - 200
          - 403
# digest: 490a0046304402203029fd1e2f21aa5afe1c63fc8bb65182545abe6f7ba79b26b90185a64b01288002200e47af776000f2f03d1f1ac1e05ae6e16849c7f388c92798b4dbf0d10c73ecba:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_trace-axd-expose-asp-net-trace-axd-exposure.yaml`](../../pocs/2026/2026_trace-axd-expose-asp-net-trace-axd-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/trace-axd-expose.yaml
- https://pentest-tools.com/vulnerabilities-exploits/aspnet-traceaxd-exposure_29291
- https://medium.com/@alihassankhan5560/microsoft-bug-bounty-how-i-found-unrestricted-access-to-trace-axd-734cd3fdddb5
- https://docs.stackhawk.com/vulnerabilities/40029/
- https://checkmarx.com/blog/ericsson-sensitive-data-exposure-via-trace-axd/
- https://www.tenable.com/plugins/nessus/10993
- https://www.acunetix.com/vulnerabilities/web/trace-axd-detected/
- https://s4e.io/tools/aspnet-traceaxd-exposure-detection-scanner
- https://www.invicti.com/web-application-vulnerabilities/asp-net-application-level-tracing-enabled
- https://portswigger.net/kb/issues/00100280_asp-net-tracing-enabled
- https://beaglesecurity.com/blog/vulnerability/trace-axd-information-disclosure.html
