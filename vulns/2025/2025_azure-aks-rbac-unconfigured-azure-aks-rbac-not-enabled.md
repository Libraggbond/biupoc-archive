---
title: 'azure-aks-rbac-unconfigured: Azure AKS RBAC Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure AKS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-rbac-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/vHIFw6zMKKyk3i30h2nA_tCLNDnjcVTG-9LLifR2Fc5oh1qe8JoELaCiMI3MfyN6fD-h27XdwknrtkQKWoQPQd5w5fSbFjyJQOqy
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-rbac-unconfigured.yaml
- https://github.com/praetorian-inc/nebula/issues/252
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://learn.microsoft.com/en-us/azure/aks/kubernetes-rbac-entra-id
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AKS/enable-azure-rbac.html
- https://orca.security/resources/blog/aks-rbac-disabled/
- https://learn.microsoft.com/en-us/azure/aks/managed-aad
- https://github.com/Azure/AKS/issues/3345
---

# azure-aks-rbac-unconfigured: Azure AKS RBAC Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vHIFw6zMKKyk3i30h2nA_tCLNDnjcVTG-9LLifR2Fc5oh1qe8JoELaCiMI3MfyN6fD-h27XdwknrtkQKWoQPQd5w5fSbFjyJQOqy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure AKS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Kubernetes Role-Based Access Control (RBAC) is enabled for all Azure Kubernetes Service (AKS) clusters in order to achieve fine-grained control over AKS cluster resources. The Kubernetes Role-Based Access Control (RBAC) represents an efficient method of regulating access to Azure Kubernetes Service resources based on the roles of individual users or groups within an organization.

## PoC

```yaml
id: azure-aks-rbac-unconfigured
info:
  name: Azure AKS RBAC Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Kubernetes Role-Based Access Control (RBAC) is enabled for all Azure Kubernetes Service (AKS) clusters in order to achieve fine-grained control over AKS cluster resources. The Kubernetes Role-Based Access Control (RBAC) represents an efficient method of regulating access to Azure Kubernetes Service resources based on the roles of individual users or groups within an organization.
  impact: |
    If RBAC is not enabled for AKS clusters, unauthorized access or unregulated permissions may occur, leading to potential security vulnerabilities.
  remediation: |
    Ensure that Kubernetes Role-Based Access Control (RBAC) is enabled for each AKS cluster by configuring it during cluster creation or modifying existing clusters to enable RBAC settings.
  reference:
    - https://docs.microsoft.com/en-us/azure/aks/concepts-identity
  tags: cloud,devops,azure,microsoft,aks,azure-cloud-config

flow: |
  code(1);
  for (let ClusterData of iterate(template.clusterList)) {
    ClusterData = JSON.parse(ClusterData);
    set("name", ClusterData.name);
    set("resourceGroup", ClusterData.resourceGroup);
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
      az aks show --name "$name" --resource-group "$resourceGroup" --query 'enableRbac'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " has RBAC not enabled"'
# digest: 4a0a0047304502200fb549a6357ba626c40b39f158908db141ce3101bb4d1cd8f49121491b8fd9ad02210091d629174538987b8e8044efcb8cd5611081f8b5e4a2e1f6f885e50bc7155913:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-aks-rbac-unconfigured-azure-aks-rbac-not-enabled.yaml`](../../pocs/2025/2025_azure-aks-rbac-unconfigured-azure-aks-rbac-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-rbac-unconfigured.yaml
- https://github.com/praetorian-inc/nebula/issues/252
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://learn.microsoft.com/en-us/azure/aks/kubernetes-rbac-entra-id
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AKS/enable-azure-rbac.html
- https://orca.security/resources/blog/aks-rbac-disabled/
- https://learn.microsoft.com/en-us/azure/aks/managed-aad
- https://github.com/Azure/AKS/issues/3345
