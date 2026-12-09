---
title: 'azure-functionapp-system-assigned-missing: System-Assigned Managed Identities for Azure Functions'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Function App
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-system-assigned-missing.yaml
biupoc_url: https://poc.biu.life/ti/s2yyYujWEEo1otUZ8XiaaZHtqQnXZBg_tEfQ9MAzcJSb1ZRJBVDn0bwDLkF3872b8EMCsuI4xHSsJx88BbR6TtCgcYafllANOskPoQJ3YEK22-BgfCWZTes9Irx_kQlCmBjXuxJy
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-system-assigned-missing.yaml
- https://learn.microsoft.com/en-us/azure/app-service/overview-managed-identity
- https://stackoverflow.com/questions/74154342/azure-system-assigned-managed-identities-for-function-app
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Functions/azure-function-system-assigned-identity.html
- https://www.red-gate.com/simple-talk/cloud/azure/azure-function-and-user-assigned-managed-identities/
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-identity-access-azure-sql-with-managed-identity
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-functionapp-system-assigned-missing: System-Assigned Managed Identities for Azure Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s2yyYujWEEo1otUZ8XiaaZHtqQnXZBg_tEfQ9MAzcJSb1ZRJBVDn0bwDLkF3872b8EMCsuI4xHSsJx88BbR6TtCgcYafllANOskPoQJ3YEK22-BgfCWZTes9Irx_kQlCmBjXuxJy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Function App
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that functions managed with Azure Function App are using system-assigned managed identities in order to allow secure application access to other Microsoft Azure cloud resources such as SQL databases, storage accounts, and key vaults. Using system-assigned managed identities minimizes risks, simplifies management, and maintains compliance with evolving Azure cloud services.

## PoC

```yaml
id: azure-functionapp-system-assigned-missing
info:
  name: System-Assigned Managed Identities for Azure Functions
  author: princechaddha
  severity: medium
  description: |
    Ensure that functions managed with Azure Function App are using system-assigned managed identities in order to allow secure application access to other Microsoft Azure cloud resources such as SQL databases, storage accounts, and key vaults. Using system-assigned managed identities minimizes risks, simplifies management, and maintains compliance with evolving Azure cloud services.
  impact: |
    Not using system-assigned managed identities may expose Azure Function Apps to security risks and compliance issues, complicating resource access management.
  remediation: |
    Enable system-assigned managed identities for your Azure Function Apps to enhance security and simplify the management of resource access.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/overview-managed-identity
  tags: cloud,devops,azure,microsoft,functionapp,azure-cloud-config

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
      az functionapp show --name $name --resource-group $resourceGroup --query 'identity.type' --output json

    matchers:
      - type: word
        words:
          - ""
          - "UserAssigned"

    extractors:
      - type: dsl
        dsl:
          - 'name + " does not use system-assigned managed identity"'
# digest: 490a00463044022051170a0867a3f69854b192581a05c51ccddb5197fa02ba2e5cfcaedf1a1ef0a302200f3e5446b58fe23453d54a6b9a0c3425788a44253c11b85cb3c7fdbb9a1e8433:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-functionapp-system-assigned-missing-system-assigned-managed-identities-for-azure-fun.yaml`](../../pocs/2025/2025_azure-functionapp-system-assigned-missing-system-assigned-managed-identities-for-azure-fun.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-system-assigned-missing.yaml
- https://learn.microsoft.com/en-us/azure/app-service/overview-managed-identity
- https://stackoverflow.com/questions/74154342/azure-system-assigned-managed-identities-for-function-app
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Functions/azure-function-system-assigned-identity.html
- https://www.red-gate.com/simple-talk/cloud/azure/azure-function-and-user-assigned-managed-identities/
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-identity-access-azure-sql-with-managed-identity
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
