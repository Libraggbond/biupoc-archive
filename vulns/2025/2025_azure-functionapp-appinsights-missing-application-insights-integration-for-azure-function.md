---
title: 'azure-functionapp-appinsights-missing: Application Insights Integration for Azure Function Apps'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Function App - App Insights
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-appinsights-missing.yaml
biupoc_url: https://poc.biu.life/ti/A1bk1_1crmBZmrLcqDtqNYPZMq_m0uInCbDVd6l3WzSUDTSVEcJs8ikTojlURAovIupuyQN3kZsiq8nDuEM_wKUymZDAE2FlN8DYXWedeIh9CnKFtS7pIsl7voTAIm5r
references:
- https://learn.microsoft.com/en-us/troubleshoot/azure/azure-functions/monitoring/functions-monitoring-appinsightslogs
- https://learn.microsoft.com/en-us/azure/azure-functions/configure-monitoring
- https://learn.microsoft.com/en-us/answers/questions/5667640/azure-function-not-running-after-enabling-applicat
- https://stackoverflow.com/questions/77953131/missing-application-insights-and-monitor-in-python-function-app
- https://www.reddit.com/r/AZURE/comments/1l9fhnc/function_app_app_insights_missing_entries/
- https://techcommunity.microsoft.com/blog/appsonazureblog/application-insights-sampling-in-azure-functions-and-missing-invocations/3641491
- https://github.com/Azure/Azure-Functions/issues/1651
- https://azure.github.io/AppService/2017/05/10/Application-Insights-integration-with-Functions-now-in-preview.html
- https://techcommunity.microsoft.com/blog/appsonazureblog/how-to-troubleshoot-azure-functions-not-visible-in-azure-portal/4495873
- https://www.c-sharpcorner.com/article/how-to-integrate-application-insights-into-azure-functions/
---

# azure-functionapp-appinsights-missing: Application Insights Integration for Azure Function Apps

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A1bk1_1crmBZmrLcqDtqNYPZMq_m0uInCbDVd6l3WzSUDTSVEcJs8ikTojlURAovIupuyQN3kZsiq8nDuEM_wKUymZDAE2FlN8DYXWedeIh9CnKFtS7pIsl7voTAIm5r) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Function App - App Insights
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the functions managed with Microsoft Azure Function App are configured to use Azure Monitor Application Insights. Application Insights is a robust APM solution designed to cater to the needs of both developers and DevOps experts. By enabling this service, you can effortlessly set up continuous monitoring for your serverless application. Application Insights excels at identifying performance irregularities and offers a suite of potent analytical tools to assist you in troubleshooting problems and gaining deep insights into user interactions with your application.

## PoC

```yaml
id: azure-functionapp-appinsights-missing
info:
  name: Application Insights Integration for Azure Function Apps
  author: princechaddha
  severity: high
  description: |
    Ensure that the functions managed with Microsoft Azure Function App are configured to use Azure Monitor Application Insights. Application Insights is a robust APM solution designed to cater to the needs of both developers and DevOps experts. By enabling this service, you can effortlessly set up continuous monitoring for your serverless application. Application Insights excels at identifying performance irregularities and offers a suite of potent analytical tools to assist you in troubleshooting problems and gaining deep insights into user interactions with your application.
  impact: |
    Without integration with Application Insights, Azure Function Apps may lack comprehensive monitoring, impacting the visibility and troubleshooting of performance issues.
  remediation: |
    Configure your Azure Function Apps to integrate with Application Insights to enable detailed monitoring and analytics capabilities.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview
  tags: cloud,devops,azure,microsoft,application-insights,azure-cloud-config

flow: |
  code(1);
  for (let AppData of iterate(template.functionApps)) {
    AppData = JSON.parse(AppData);
    set("name", AppData.name);
    set("resourceGroup", AppData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az functionapp list --query '[*].{name:name, resourceGroup:resourceGroup}' --output json

    extractors:
      - type: json
        name: functionApps
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az functionapp config appsettings list --name $name --resource-group $resourceGroup --query '[*].name' --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "APPINSIGHTS_INSTRUMENTATIONKEY"
        negative: true

      - type: word
        part: body
        words:
          - "["

    extractors:
      - type: dsl
        dsl:
          - 'name + " does not have Application Insights integration enabled"'
# digest: 4b0a0048304602210082a64b233178e9ce47ccfceb680640f78708d5703000894d83f21e8a9d1a0e54022100ee286e0af191b5cffca3c962d83ed8ffb799ddb72dc6205a63ee8286750e3055:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-functionapp-appinsights-missing-application-insights-integration-for-azure-function.yaml`](../../pocs/2025/2025_azure-functionapp-appinsights-missing-application-insights-integration-for-azure-function.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-appinsights-missing.yaml
- https://learn.microsoft.com/en-us/troubleshoot/azure/azure-functions/monitoring/functions-monitoring-appinsightslogs
- https://learn.microsoft.com/en-us/azure/azure-functions/configure-monitoring
- https://learn.microsoft.com/en-us/answers/questions/5667640/azure-function-not-running-after-enabling-applicat
- https://stackoverflow.com/questions/77953131/missing-application-insights-and-monitor-in-python-function-app
- https://www.reddit.com/r/AZURE/comments/1l9fhnc/function_app_app_insights_missing_entries/
- https://techcommunity.microsoft.com/blog/appsonazureblog/application-insights-sampling-in-azure-functions-and-missing-invocations/3641491
- https://github.com/Azure/Azure-Functions/issues/1651
- https://azure.github.io/AppService/2017/05/10/Application-Insights-integration-with-Functions-now-in-preview.html
- https://techcommunity.microsoft.com/blog/appsonazureblog/how-to-troubleshoot-azure-functions-not-visible-in-azure-portal/4495873
- https://www.c-sharpcorner.com/article/how-to-integrate-application-insights-into-azure-functions/
