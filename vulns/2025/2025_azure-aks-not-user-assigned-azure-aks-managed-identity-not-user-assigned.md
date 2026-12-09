---
title: 'azure-aks-not-user-assigned: Azure AKS Managed Identity Not User-Assigned'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure AKS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-not-user-assigned.yaml
biupoc_url: https://poc.biu.life/ti/zkbDFs5sIVoSq1HcVyCcem22bRvy_dRnu9tS-C_4o0h7yzraieuE40GR56CoKMBhkXt11y8HgQ4RPfpHrCyOklhQLRwrrQvq_rCtk-b-HtrCRVwRFVPjrA
references:
- https://learn.microsoft.com/en-us/azure/aks/managed-identity-overview
- https://learn.microsoft.com/en-us/azure/aks/user-assigned-managed-identity
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AKS/user-assigned-managed-identity.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-not-user-assigned.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://azurebuddy.online/tips-tricks/intro-nuclei-azure/
- https://learn.microsoft.com/en-us/azure/aks/concepts-identity
- https://github.com/Azure/AKS/issues/3498
---

# azure-aks-not-user-assigned: Azure AKS Managed Identity Not User-Assigned

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zkbDFs5sIVoSq1HcVyCcem22bRvy_dRnu9tS-C_4o0h7yzraieuE40GR56CoKMBhkXt11y8HgQ4RPfpHrCyOklhQLRwrrQvq_rCtk-b-HtrCRVwRFVPjrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure AKS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure Kubernetes Service (AKS) clusters are using user-assigned managed identities for fine-grained control over access permissions.

## PoC

```yaml
id: azure-aks-not-user-assigned
info:
  name: Azure AKS Managed Identity Not User-Assigned
  author: princechaddha
  severity: high
  description: |
    Ensure that your Azure Kubernetes Service (AKS) clusters are using user-assigned managed identities for fine-grained control over access permissions.
  impact: |
    Not using user-assigned managed identities for AKS clusters can result in less granular control over access permissions, potentially leading to unauthorized access or misconfigurations.
  remediation: |
    Configure your AKS clusters to use user-assigned managed identities by updating the identity type in the AKS cluster settings and specifying the appropriate managed identities.
  reference:
    - https://docs.microsoft.com/en-us/azure/aks/use-managed-identity
  tags: cloud,devops,azure,microsoft,aks,azure-cloud-config

flow: |
  code(1);
  for (let ClusterInfo of iterate(template.clusterList)) {
    ClusterInfo = JSON.parse(ClusterInfo);
    set("name", ClusterInfo.name);
    set("resourceGroup", ClusterInfo.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az aks list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

    extractors:
      - type: json
        name: clusterList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az aks show --name "$name" --resource-group "$resourceGroup" --query 'identity'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"type": "SystemAssigned"'
          - '"userAssignedIdentities": null'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'name + " in resource group " + resourceGroup + " does not use user-assigned managed identities"'
# digest: 4a0a004730450221009909fff1a07e1ed0f76fe72be5ed61d6d03399b2915f7915f0370220f506244302203e4631e0abf7ba2c1ee50b605d56867fe28e2f36663ef58dc08b1cf73d32e39b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-aks-not-user-assigned-azure-aks-managed-identity-not-user-assigned.yaml`](../../pocs/2025/2025_azure-aks-not-user-assigned-azure-aks-managed-identity-not-user-assigned.yaml)


## 参考链接

- https://learn.microsoft.com/en-us/azure/aks/managed-identity-overview
- https://learn.microsoft.com/en-us/azure/aks/user-assigned-managed-identity
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AKS/user-assigned-managed-identity.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-not-user-assigned.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://azurebuddy.online/tips-tricks/intro-nuclei-azure/
- https://learn.microsoft.com/en-us/azure/aks/concepts-identity
- https://github.com/Azure/AKS/issues/3498
