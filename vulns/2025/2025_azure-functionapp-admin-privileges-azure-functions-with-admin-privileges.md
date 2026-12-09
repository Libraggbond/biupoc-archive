---
title: 'azure-functionapp-admin-privileges: Azure Functions with Admin Privileges'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Functionapp
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-admin-privileges.yaml
biupoc_url: https://poc.biu.life/ti/qzcuBx3LHkTEsrzXqV7vw4mjNHq06TKjbPfVvY4f6r-wMbxeRQFzWxvqwKdUcQ7mG9LTyJNP3jXHMF_FvdSiI2I1FQxP3mrgj0R0RtlCEZMh
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Functions/azure-function-admin-permissions.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-admin-privileges.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.netspi.com/blog/technical-blog/cloud-pentesting/azure-function-apps/
- https://learn.microsoft.com/en-us/azure/azure-functions/security-concepts
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-functionapp-admin-privileges: Azure Functions with Admin Privileges

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qzcuBx3LHkTEsrzXqV7vw4mjNHq06TKjbPfVvY4f6r-wMbxeRQFzWxvqwKdUcQ7mG9LTyJNP3jXHMF_FvdSiI2I1FQxP3mrgj0R0RtlCEZMh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Functionapp
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your functions managed with Microsoft Azure Function App don't have privileged administrative permissions in order to promote the Principle of Least Privilege (POLP) and provide your functions the minimal amount of access required to perform their tasks.

## PoC

```yaml
id: azure-functionapp-admin-privileges
info:
  name: Azure Functions with Admin Privileges
  author: princechaddha
  severity: medium
  description: |
    Ensure that your functions managed with Microsoft Azure Function App don't have privileged administrative permissions in order to promote the Principle of Least Privilege (POLP) and provide your functions the minimal amount of access required to perform their tasks.
  impact: |
    Having administrative privileges can expose Azure Function Apps to unnecessary risks and potential security breaches, violating the principle of least privilege.
  remediation: |
    Review and restrict the roles assigned to function apps to ensure they only have permissions necessary for their operation. Modify the roles through Azure portal or Azure CLI.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-functions/functions-reference
  tags: cloud,devops,azure,microsoft,functionapp,azure-cloud-config

flow: |
  code(1);
  for (let functionName of iterate(template.functionNames)) {
    AppData = JSON.parse(functionName);
    set("functionName", AppData.name)
    set("resourceGroup", AppData.resourceGroup)
    code(2);
    for (let assignee of iterate(template.assignees)) {
      set("assignee", assignee)
      code(3)
    }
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
        name: functionNames
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az functionapp show --name $functionName --resource-group $resourceGroup --query 'identity.userAssignedIdentities' --output json

    extractors:
      - type: json
        name: assignees
        internal: true
        json:
          - '.[].principalId'

  - engine:
      - sh
      - bash
    source: |
      az role assignment list --assignee $assignee --all --output json

    matchers:
      - type: word
        words:
          - 'Owner'
          - 'Contributor'
          - 'User Access Administrator'
          - 'Role Based Access Control Administrator'

    extractors:
      - type: json
        name: roleAssignments
        internal: true
        json:
          - '.[].roleDefinitionName'

      - type: dsl
        dsl:
          - 'functionName + " has admin privileges with role " + roleAssignment + " in resource group " + resourceGroup'
# digest: 4b0a00483046022100fcd9e3c8d14e23762d7f4677552addd368c6cac75b99fba7c8e2e85a4822956a02210096be346b573975c30b2fd960f25b56eb66e98180205341d1cf28fe256c350268:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-functionapp-admin-privileges-azure-functions-with-admin-privileges.yaml`](../../pocs/2025/2025_azure-functionapp-admin-privileges-azure-functions-with-admin-privileges.yaml)


## 参考链接

- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Functions/azure-function-admin-permissions.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-admin-privileges.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.netspi.com/blog/technical-blog/cloud-pentesting/azure-function-apps/
- https://learn.microsoft.com/en-us/azure/azure-functions/security-concepts
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
