---
title: 'azure-apim-resource-logs-not-configured: Azure API Management Service Resource Logs Not Configured'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure API Management
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-resource-logs-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/1DI7370N7PnpGWCPDYskV-DVs2GCYM3Kg-2yhvFsdpV2qUs-ITj3nwqtgr78C-RPMT0oS2ZcIhC5LFONDH2EbuqJ1wNa4vc7KPVaWmGUYxFl7jQwiO1o3BgrX8eMGhwoF1inuPeC4x64Sg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-resource-logs-not-configured.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-use-azure-monitor
- https://learn.microsoft.com/en-us/answers/questions/2277420/why-are-my-api-management-logs-missing
- https://www.reddit.com/r/AZURE/comments/1dy3zkh/in_api_management_what_could_be_the_reason_for/
- https://learn.microsoft.com/en-us/azure/api-management/how-to-configure-cloud-metrics-logs
- https://www.binadox.com/blog/binadox-article-enable-resource-logs/
- https://techcommunity.microsoft.com/blog/azurepaasblog/troubleshooting-4xx-and-5xx-errors-with-azure-apim-services/2115752
---

# azure-apim-resource-logs-not-configured: Azure API Management Service Resource Logs Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1DI7370N7PnpGWCPDYskV-DVs2GCYM3Kg-2yhvFsdpV2qUs-ITj3nwqtgr78C-RPMT0oS2ZcIhC5LFONDH2EbuqJ1wNa4vc7KPVaWmGUYxFl7jQwiO1o3BgrX8eMGhwoF1inuPeC4x64Sg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure API Management
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure API Management API services are configured to use resource logs to collect valuable information on API Management operations and errors. By enabling resource logs through a diagnostic setting, you can gather extensive information on the API requests received and handled by the Azure API Management service gateway.

## PoC

```yaml
id: azure-apim-resource-logs-not-configured
info:
  name: Azure API Management Service Resource Logs Not Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Azure API Management API services are configured to use resource logs to collect valuable information on API Management operations and errors. By enabling resource logs through a diagnostic setting, you can gather extensive information on the API requests received and handled by the Azure API Management service gateway.
  impact: |
    Failing to configure resource logs for Azure API Management services could result in a lack of visibility into API performance and errors, hindering effective management and troubleshooting.
  remediation: |
    Ensure that resource logs are enabled by setting up diagnostic settings for each Azure API Management service instance. This should include capturing all logs related to API operations and errors.
  reference:
    - https://docs.microsoft.com/en-us/azure/api-management/api-management-howto-use-diagnostic-logs
  tags: cloud,devops,azure,microsoft,api-management,azure-cloud-config

flow: |
  code(1);
  for (let Resource of iterate(template.resourceList)) {
    Resource = JSON.parse(Resource);
    set("resource", Resource.name);
    set("resourceGroup", Resource.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az apim list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

    extractors:
      - type: json
        name: resourceList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az monitor diagnostic-settings list --resource $resource --resource-group $resourceGroup --resource-type "Microsoft.ApiManagement/service" --query '[*].name'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - 'resource + " in " + resourceGroup + " does not have resource logs configured for Azure API Management services"'
# digest: 490a00463044022064587c1db5646ff447c93cec44664b91f4fcf69052d429106bff5551686ccee002201087b7689aca0bc8edc129d9dc019199dd09d7554de773a8fb6e0b8ff80063e1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-apim-resource-logs-not-configured-azure-api-management-service-resource-logs-not-con.yaml`](../../pocs/2025/2025_azure-apim-resource-logs-not-configured-azure-api-management-service-resource-logs-not-con.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-resource-logs-not-configured.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-use-azure-monitor
- https://learn.microsoft.com/en-us/answers/questions/2277420/why-are-my-api-management-logs-missing
- https://www.reddit.com/r/AZURE/comments/1dy3zkh/in_api_management_what_could_be_the_reason_for/
- https://learn.microsoft.com/en-us/azure/api-management/how-to-configure-cloud-metrics-logs
- https://www.binadox.com/blog/binadox-article-enable-resource-logs/
- https://techcommunity.microsoft.com/blog/azurepaasblog/troubleshooting-4xx-and-5xx-errors-with-azure-apim-services/2115752
