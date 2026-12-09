---
title: 'azure-aks-network-contrib-unassigned: Azure AKS Network Contributor Role Unassigned'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure aks network contrib unassigned
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-network-contrib-unassigned.yaml
biupoc_url: https://poc.biu.life/ti/yGDxNxber4_awZcOgzscnhQ77Ct1sUVxjgR9yhXuEEM_ADbWoIZP7N0ZQYPAE1sJaMHTeqcpsnkkIEnKVJVsNJl5aNSNF7Ke6hRZsjmLR1e7FgpsmARLGUhC
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-network-contrib-unassigned.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://www.binadox.com/blog/binadox-article-cluster-ddentity-network-contributor-role/
- https://learn.microsoft.com/en-us/azure/aks/concepts-identity
- https://learn.microsoft.com/en-us/azure/aks/configure-kubenet
- https://learn.microsoft.com/en-us/azure/aks/use-byo-cni
- https://serverfault.com/questions/1077927/what-is-the-right-way-to-assign-network-contributor-role-to-an-aks-cluster-via-a
- https://github.com/Azure/terraform-azurerm-aks/issues/405
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-aks-network-contrib-unassigned: Azure AKS Network Contributor Role Unassigned

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yGDxNxber4_awZcOgzscnhQ77Ct1sUVxjgR9yhXuEEM_ADbWoIZP7N0ZQYPAE1sJaMHTeqcpsnkkIEnKVJVsNJl5aNSNF7Ke6hRZsjmLR1e7FgpsmARLGUhC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure aks network contrib unassigned
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Azure Kubernetes Service (AKS) clusters are using the Network Contributor role for managing networking resources and accessing other Azure services within an Azure Virtual Network (VNet). The Network Contributor role enables seamless network management, facilitates service integration, and enhances overall security.

## PoC

```yaml
id: azure-aks-network-contrib-unassigned
info:
  name: Azure AKS Network Contributor Role Unassigned
  author: princechaddha
  severity: medium
  description: |
    Ensure that Azure Kubernetes Service (AKS) clusters are using the Network Contributor role for managing networking resources and accessing other Azure services within an Azure Virtual Network (VNet). The Network Contributor role enables seamless network management, facilitates service integration, and enhances overall security.
  impact: |
    If AKS clusters are not using the Network Contributor role, this may restrict their capabilities in managing network resources effectively, potentially leading to suboptimal service integration and security posture.
  remediation: |
    Ensure that the Network Contributor role is assigned to your AKS clusters within Azure to enable proper management of networking resources. This can be configured in the IAM settings of the Azure portal.
  reference:
    - https://docs.microsoft.com/en-us/azure/aks/manage-azure-rbac
  tags: cloud,devops,azure,microsoft,aks,azure-cloud-config

flow: |
  code(1);
  for (let ClusterData of iterate(template.clusterList)) {
    ClusterData = JSON.parse(ClusterData);
    set("name", ClusterData.name);
    set("resourceGroup", ClusterData.resourceGroup);
    code(2);
    for(let subscriptionNames of iterate(template.subscription)){
      set("subscription", subscriptionNames)
      code(3);
      }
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
      az aks show --name "$name" --resource-group "$resourceGroup" --query 'id'

    extractors:
      - type: json
        name: subscription
        internal: true
        json:
          - '.'

  - engine:
      - sh
      - bash
    source: |
      az role assignment list --scope "$subscription" --output json --query '[*].roleDefinitionName'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Network Contributor"
        negative: true

      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - 'name + " in resource group " + resourceGroup + " does not have Network Contributor role assigned"'
# digest: 4b0a00483046022100dbf142975bc26a76671718c1276d4036e34d387dfab23f3f4a8f985e0159a9fc022100fc42fe9ee71f7aed0228b4fd605ed597b31885330e229b82b86854889e996b2b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-aks-network-contrib-unassigned-azure-aks-network-contributor-role-unassigned.yaml`](../../pocs/2025/2025_azure-aks-network-contrib-unassigned-azure-aks-network-contributor-role-unassigned.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-network-contrib-unassigned.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://www.binadox.com/blog/binadox-article-cluster-ddentity-network-contributor-role/
- https://learn.microsoft.com/en-us/azure/aks/concepts-identity
- https://learn.microsoft.com/en-us/azure/aks/configure-kubenet
- https://learn.microsoft.com/en-us/azure/aks/use-byo-cni
- https://serverfault.com/questions/1077927/what-is-the-right-way-to-assign-network-contributor-role-to-an-aks-cluster-via-a
- https://github.com/Azure/terraform-azurerm-aks/issues/405
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
