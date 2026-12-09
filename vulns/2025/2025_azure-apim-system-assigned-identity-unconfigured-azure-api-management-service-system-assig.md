---
title: 'azure-apim-system-assigned-identity-unconfigured: Azure API Management Service System-Assigned Managed Identity Not Configured'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure API Management
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-system-assigned-identity-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/uiCFjzfaqUO3qGUyItUKqgO6AdIeK3WCViUk_tuufyH1QOdV2FEUMrOtZ45k41656PZeCDANb8iFSxctKJ_w2FKqJkwRPDyP-7XWwCNMKM_VI5hpTB85SlBx9RgCt4szgZGNQYiRRgTP2dbsHxtnhzJSWayG
references:
- https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-use-managed-service-identity
- https://learn.microsoft.com/en-us/answers/questions/1355154/how-to-authenticate-system-assigned-manage-identit
- https://stackoverflow.com/questions/66565858/managed-service-identity-must-be-configured-to-use-authentication-token-policy
- https://github.com/Azure/azure-rest-api-specs/issues/42511
- https://learn.microsoft.com/en-us/azure/api-management/authentication-managed-identity-policy
- https://www.linkedin.com/pulse/api-security-managed-identities-aymen-furter
- https://momosuke-san.medium.com/strengthen-your-api-security-with-azure-api-management-managed-identities-no-secrets-required-8be92594dc8d
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.APIM.ManagedIdentity/
---

# azure-apim-system-assigned-identity-unconfigured: Azure API Management Service System-Assigned Managed Identity Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uiCFjzfaqUO3qGUyItUKqgO6AdIeK3WCViUk_tuufyH1QOdV2FEUMrOtZ45k41656PZeCDANb8iFSxctKJ_w2FKqJkwRPDyP-7XWwCNMKM_VI5hpTB85SlBx9RgCt4szgZGNQYiRRgTP2dbsHxtnhzJSWayG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure API Management
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure API Management service instances are using system-assigned managed identities in order to allow secure access to other Microsoft Azure protected resources such as Azure Key Vaults. Using system-assigned managed identities minimizes risks, simplifies management, and maintains compliance with evolving cloud services.

## PoC

```yaml
id: azure-apim-system-assigned-identity-unconfigured
info:
  name: Azure API Management Service System-Assigned Managed Identity Not Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Azure API Management service instances are using system-assigned managed identities in order to allow secure access to other Microsoft Azure protected resources such as Azure Key Vaults. Using system-assigned managed identities minimizes risks, simplifies management, and maintains compliance with evolving cloud services.
  impact: |
    If system-assigned managed identities are not enabled for Azure API Management service instances, it may lead to insecure access management and complicates credentials management, increasing the risk of security breaches.
  remediation: |
    Enable system-assigned managed identities for your Azure API Management service instances through the Azure portal or by configuring the ARM template of your instance to include a system-assigned identity.
  reference:
    - https://docs.microsoft.com/en-us/azure/api-management/api-management-howto-use-managed-service-identity
  tags: cloud,devops,azure,microsoft,api-management,azure-cloud-config

flow: |
  code(1);
  for (let ApiService of iterate(template.apiServiceList)) {
    ApiService = JSON.parse(ApiService);
    set("name", ApiService.name);
    set("resourceGroup", ApiService.resourceGroup);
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
        name: apiServiceList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az apim show --name "$name" --resource-group "$resourceGroup" --query 'identity.type'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "UserAssigned"
          - "none"

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have a system-assigned managed identity enabled"'
# digest: 4b0a00483046022100f496c2598d8552c0f41009f2add575a7b33bbd99f36cdfe69b39e38992cb69a8022100b61dd7611417eeed2bc46c93477ff56f9c3b0340e93157ee76cd616857bdd699:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-apim-system-assigned-identity-unconfigured-azure-api-management-service-system-assig.yaml`](../../pocs/2025/2025_azure-apim-system-assigned-identity-unconfigured-azure-api-management-service-system-assig.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-system-assigned-identity-unconfigured.yaml
- https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-use-managed-service-identity
- https://learn.microsoft.com/en-us/answers/questions/1355154/how-to-authenticate-system-assigned-manage-identit
- https://stackoverflow.com/questions/66565858/managed-service-identity-must-be-configured-to-use-authentication-token-policy
- https://github.com/Azure/azure-rest-api-specs/issues/42511
- https://learn.microsoft.com/en-us/azure/api-management/authentication-managed-identity-policy
- https://www.linkedin.com/pulse/api-security-managed-identities-aymen-furter
- https://momosuke-san.medium.com/strengthen-your-api-security-with-azure-api-management-managed-identities-no-secrets-required-8be92594dc8d
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.APIM.ManagedIdentity/
