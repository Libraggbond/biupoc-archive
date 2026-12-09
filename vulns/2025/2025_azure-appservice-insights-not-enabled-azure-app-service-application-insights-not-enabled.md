---
title: 'azure-appservice-insights-not-enabled: Azure App Service Application Insights Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure App Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-insights-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/_M_l4Q4MEUSx2PQLvimNS-EryOWLDljge_mK0Ian0gFUM1QtqXZY7zGHRqjsGi-nZ0Ifxa14ZmahInUQk9w3p6pddhJ_UrV_vRcON8laGylOqlNDWrkw0l9KK4KMjWQ
references:
- https://learn.microsoft.com/en-us/troubleshoot/azure/azure-monitor/app-insights/telemetry/troubleshoot-app-service-issues
- https://learn.microsoft.com/en-us/answers/questions/4170/enable-application-insights-in-appservice
- https://stackoverflow.com/questions/70607805/azure-app-insights-are-not-working-after-the-application-is-being-deployed-to-az
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-application-insights.html
- https://davidgiard.com/enabling-azure-application-insights-for-an-app-service
- https://learn.microsoft.com/en-us/azure/azure-monitor/profiler/profiler
- https://docs.newrelic.com/docs/apm/agents/net-agent/azure-installation/no-data-reporting-microsoft-application-insights/
- https://jonjam.medium.com/azure-application-insights-with-app-service-enable-all-the-things-e3c7e13546bf
---

# azure-appservice-insights-not-enabled: Azure App Service Application Insights Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_M_l4Q4MEUSx2PQLvimNS-EryOWLDljge_mK0Ian0gFUM1QtqXZY7zGHRqjsGi-nZ0Ifxa14ZmahInUQk9w3p6pddhJ_UrV_vRcON8laGylOqlNDWrkw0l9KK4KMjWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure App Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Application Insights feature is enabled for all your Microsoft Azure App Services applications in order to provide advanced application monitoring. Application Insights is an extensible Application Performance Management (APM) service for developers and DevOps professionals available as monitoring feature within Azure cloud. The feature monitors your live App Services applications to automatically detect performance anomalies. It includes powerful analytics tools to help diagnose issues and understand what users do with your application. Application Insights can be enabled for apps on various platforms including .NET, Node.js, and Java EE, hosted on-premises, hybrid, or other public cloud platforms.

## PoC

```yaml
id: azure-appservice-insights-not-enabled
info:
  name: Azure App Service Application Insights Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Application Insights feature is enabled for all your Microsoft Azure App Services applications in order to provide advanced application monitoring. Application Insights is an extensible Application Performance Management (APM) service for developers and DevOps professionals available as monitoring feature within Azure cloud. The feature monitors your live App Services applications to automatically detect performance anomalies. It includes powerful analytics tools to help diagnose issues and understand what users do with your application. Application Insights can be enabled for apps on various platforms including .NET, Node.js, and Java EE, hosted on-premises, hybrid, or other public cloud platforms.
  impact: |
    Not enabling Application Insights may lead to a lack of vital application performance data and missed opportunities for optimizing application responsiveness and troubleshooting issues.
  remediation: |
    Enable Application Insights for Azure App Services applications through the Azure portal or by using the Azure CLI to ensure comprehensive monitoring and management of application performance.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview
  tags: cloud,devops,azure,microsoft,application-insights,azure-cloud-config

flow: |
  code(1);
  for (let AppServiceData of iterate(template.appServiceList)) {
    AppServiceData = JSON.parse(AppServiceData);
    set("name", AppServiceData.name);
    set("resourceGroup", AppServiceData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az webapp list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

    extractors:
      - type: json
        name: appServiceList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az webapp config appsettings list --name $name --resource-group $resourceGroup --output json

    matchers:
      - type: word
        words:
          - "APPLICATIONINSIGHTS_CONNECTION_STRING"
          - "APPINSIGHTS_INSTRUMENTATIONKEY"
        condition: and
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have Application Insights enabled"'
# digest: 4a0a00473045022100b7d4d123a734684a582677c106f7c31c1353932f8bbc92618ed8468367db0a3d02201af6f1dd405f37e7a9b101bbd08e9bac9a5d2b74dfd9bc4da7e078fc3d5fc34a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-insights-not-enabled-azure-app-service-application-insights-not-enabled.yaml`](../../pocs/2025/2025_azure-appservice-insights-not-enabled-azure-app-service-application-insights-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-insights-not-enabled.yaml
- https://learn.microsoft.com/en-us/troubleshoot/azure/azure-monitor/app-insights/telemetry/troubleshoot-app-service-issues
- https://learn.microsoft.com/en-us/answers/questions/4170/enable-application-insights-in-appservice
- https://stackoverflow.com/questions/70607805/azure-app-insights-are-not-working-after-the-application-is-being-deployed-to-az
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-application-insights.html
- https://davidgiard.com/enabling-azure-application-insights-for-an-app-service
- https://learn.microsoft.com/en-us/azure/azure-monitor/profiler/profiler
- https://docs.newrelic.com/docs/apm/agents/net-agent/azure-installation/no-data-reporting-microsoft-application-insights/
- https://jonjam.medium.com/azure-application-insights-with-app-service-enable-all-the-things-e3c7e13546bf
