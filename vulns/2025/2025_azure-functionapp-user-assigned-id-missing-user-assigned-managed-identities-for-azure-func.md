---
title: 'azure-functionapp-user-assigned-id-missing: User-Assigned Managed Identities for Azure Functions'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Function App
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-user-assigned-id-missing.yaml
biupoc_url: https://poc.biu.life/ti/MMyNR-N1jaijmOqwfQGtVXkSNtxLZUosXSlNutGnYkfnyr5nhzJIjIdhS2d7mVb8G3WnSZ20uvLrSJeBc9ZEPQu1RrE2Ep-Z5ax0tFYJWdzmLUdCTM9tVW0iWThOkTx24Ox1V244XQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cloud/azure/functions/azure-functionapp-user-assigned-id-missing.yaml
- https://learn.microsoft.com/en-us/azure/app-service/overview-managed-identity
- https://learn.microsoft.com/en-us/answers/questions/1662476/function-app-error-no-user-assigned-or-delegated-m
- https://jeroen-vdb.medium.com/user-assigned-managed-identity-in-azure-functions-with-azure-identity-c0dd41a0ef4d
- https://www.red-gate.com/simple-talk/cloud/azure/azure-function-and-user-assigned-managed-identities/
- https://learn.microsoft.com/en-us/cli/azure/functionapp/identity?view=azure-cli-latest
- https://github.com/Azure/azure-functions-host/issues/10238
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Functions/azure-function-user-assigned-identity.html
- https://stackoverflow.com/questions/69451720/unable-to-use-user-managed-identity-with-azure-function-app
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-functionapp-user-assigned-id-missing: User-Assigned Managed Identities for Azure Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MMyNR-N1jaijmOqwfQGtVXkSNtxLZUosXSlNutGnYkfnyr5nhzJIjIdhS2d7mVb8G3WnSZ20uvLrSJeBc9ZEPQu1RrE2Ep-Z5ax0tFYJWdzmLUdCTM9tVW0iWThOkTx24Ox1V244XQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Function App
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that functions managed with Azure Function App are using user-assigned managed identities for fine-grained control over access permissions.

## PoC

```yaml
id: azure-functionapp-user-assigned-id-missing
info:
  name: User-Assigned Managed Identities for Azure Functions
  author: princechaddha
  severity: medium
  description: |
    Ensure that functions managed with Azure Function App are using user-assigned managed identities for fine-grained control over access permissions.
  impact: |
    Using default or system-assigned identities can limit the granularity of access control, potentially allowing broader than necessary access to resources.
  remediation: |
    Configure user-assigned managed identities for your Azure Function Apps to gain more granular control over permissions and reduce potential security risks.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/overview-managed-identity
  tags: cloud,devops,azure,microsoft,functionapp,azure-cloud-config

flow: |
  code(1);
  for (let AppData of iterate(template.functionApps)) {
    AppData = JSON.parse(AppData)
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
      az functionapp list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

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
          - "SystemAssigned"
          - ""

    extractors:
      - type: dsl
        dsl:
          - 'name + " does not use user-assigned managed identity"'
# digest: 4b0a0048304602210085a1797351e11b25bb80977ade24a774f0fd6b2015ab8177c9d7c321a326709a022100ca38ed41d8ef5d584b0a171a9e715917b323113933aab88a067c7ee58773f73b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-functionapp-user-assigned-id-missing-user-assigned-managed-identities-for-azure-func.yaml`](../../pocs/2025/2025_azure-functionapp-user-assigned-id-missing-user-assigned-managed-identities-for-azure-func.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-user-assigned-id-missing.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cloud/azure/functions/azure-functionapp-user-assigned-id-missing.yaml
- https://learn.microsoft.com/en-us/azure/app-service/overview-managed-identity
- https://learn.microsoft.com/en-us/answers/questions/1662476/function-app-error-no-user-assigned-or-delegated-m
- https://jeroen-vdb.medium.com/user-assigned-managed-identity-in-azure-functions-with-azure-identity-c0dd41a0ef4d
- https://www.red-gate.com/simple-talk/cloud/azure/azure-function-and-user-assigned-managed-identities/
- https://learn.microsoft.com/en-us/cli/azure/functionapp/identity?view=azure-cli-latest
- https://github.com/Azure/azure-functions-host/issues/10238
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Functions/azure-function-user-assigned-identity.html
- https://stackoverflow.com/questions/69451720/unable-to-use-user-managed-identity-with-azure-function-app
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
