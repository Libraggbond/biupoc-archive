---
title: 'azure-instrumentation-key-exposure: Azure Instrumentation Key - Exposure'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/azure/azure-instrumentation-key-exposure.yaml
biupoc_url: https://poc.biu.life/ti/0NeVRzP1iGklF9mUgQhlX6v_LOrLXD2xnBkbIb2nEq-5Dx64OORWKi8gSsTj3BOS50x2GEomiwkyqx-EuJUSg0oY7xpD84M5J7Y_QQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/azure-instrumentation-key-exposure_28631
- https://www.reddit.com/r/bugbounty/comments/1riwwvs/azure_instrumentation_key_exposure_confusion/
- https://www.linkedin.com/posts/sidhanta-palei-58791323b_applicationsecurity-bugbounty-responsibledisclosure-activity-7337854985994436608-Hozp
- https://systemweakness.com/how-i-uncovered-sensitive-data-in-a-public-config-file-and-injected-fake-logs-46496eb18f50
- https://medium.com/@salaheddine_kalada/exploiting-misconfigured-azure-application-insights-a-1000-bug-bounty-win-cf16f6ad2ff0
- https://learn.microsoft.com/en-us/azure/azure-monitor/app/connection-strings
- https://devblogs.microsoft.com/premier-developer/alternative-way-to-protect-your-application-insights-instrumentation-key-in-javascript/
- https://github.com/microsoft/ApplicationInsights-JS/issues/281
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
---

# azure-instrumentation-key-exposure: Azure Instrumentation Key - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0NeVRzP1iGklF9mUgQhlX6v_LOrLXD2xnBkbIb2nEq-5Dx64OORWKi8gSsTj3BOS50x2GEomiwkyqx-EuJUSg0oY7xpD84M5J7Y_QQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected exposed Azure Application Insights Instrumentation Keys (classic ikey format) in HTTP responses, which allowed anyone to send telemetry data and, in some older configurations, could enable read access via undocumented or legacy APIs.

## PoC

```yaml
id: azure-instrumentation-key-exposure

info:
  name: Azure Instrumentation Key - Exposure
  author: pussycat0x
  severity: medium
  description: |
    Detected exposed Azure Application Insights Instrumentation Keys (classic ikey format) in HTTP responses, which allowed anyone to send telemetry data and, in some older configurations, could enable read access via undocumented or legacy APIs.
  reference:
    - https://learn.microsoft.com/en-us/azure/azure-monitor/app/connection-strings
    - http://www.medic-consulting.com/2016/07/10/Share-Asp-Net-Core-appsettings-json-with-Service-Fabric-Microservices/
  metadata:
    max-request: 2
    verified: true
  tags: exposure,azure,instrumentation,appinsights,token,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/appsettings.json"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'InstrumentationKey'
          - 'instrumentationKey'
          - 'APPINSIGHTS_INSTRUMENTATIONKEY'
          - '<InstrumentationKey>'
        condition: or

      - type: regex
        part: body
        regex:
          - 'instrumentationKey:"([0-9a-z-]+)"'
          - '<InstrumentationKey>(.*)</InstrumentationKey>'
          - 'APPINSIGHTS_INSTRUMENTATIONKEY=([a-z0-9-]+)'
          - 'InstrumentationKey": "([0-9a-z-]+)"'
        condition: or

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - 'instrumentationKey:"([0-9a-z-]+)"'
          - '<InstrumentationKey>(.*)</InstrumentationKey>'
          - 'APPINSIGHTS_INSTRUMENTATIONKEY=([a-z0-9-]+)'
          - 'InstrumentationKey": "([0-9a-z-]+)"'
# digest: 4b0a00483046022100f670f50e16fabf3a4d8ebf3a66d42b54d00b8763f2e827bc485e2f181ae84ab0022100b13982a898fd4e5ca37f6afdc93a4ac87f7bfdf0a7fc90b67f759815060aca48:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_azure-instrumentation-key-exposure-azure-instrumentation-key-exposure.yaml`](../../pocs/2026/2026_azure-instrumentation-key-exposure-azure-instrumentation-key-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/azure/azure-instrumentation-key-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/azure-instrumentation-key-exposure_28631
- https://www.reddit.com/r/bugbounty/comments/1riwwvs/azure_instrumentation_key_exposure_confusion/
- https://www.linkedin.com/posts/sidhanta-palei-58791323b_applicationsecurity-bugbounty-responsibledisclosure-activity-7337854985994436608-Hozp
- https://systemweakness.com/how-i-uncovered-sensitive-data-in-a-public-config-file-and-injected-fake-logs-46496eb18f50
- https://medium.com/@salaheddine_kalada/exploiting-misconfigured-azure-application-insights-a-1000-bug-bounty-win-cf16f6ad2ff0
- https://learn.microsoft.com/en-us/azure/azure-monitor/app/connection-strings
- https://devblogs.microsoft.com/premier-developer/alternative-way-to-protect-your-application-insights-instrumentation-key-in-javascript/
- https://github.com/microsoft/ApplicationInsights-JS/issues/281
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
