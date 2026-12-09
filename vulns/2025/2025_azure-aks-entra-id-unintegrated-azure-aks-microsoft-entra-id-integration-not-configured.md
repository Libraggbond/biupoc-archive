---
title: 'azure-aks-entra-id-unintegrated: Azure AKS Microsoft Entra ID Integration Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure AKS Entra ID
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-entra-id-unintegrated.yaml
biupoc_url: https://poc.biu.life/ti/fAYlaHWDJVGIzLgnofzwdETxsqwP2G4R7KAEt44Ku2SqMIiYp2u8WfhWLfX16qRyHBAZZbbc9B0scdoDooaJBSAH1zX6S-Ho0oW3jJQ1K4dALM9U-SNxxMm4Uh1gMzQfZGp4Amhh
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-entra-id-unintegrated.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://azurebuddy.online/tips-tricks/intro-nuclei-azure/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/aks/entra-id-control-plane-authentication
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AKS/aks-aad-integration.html
- https://www.azadvertizer.net/azpolicyadvertizer/450d2877-ebea-41e8-b00c-e286317d21bf.html
- https://learn.microsoft.com/en-us/azure/aks/kubernetes-rbac-entra-id
---

# azure-aks-entra-id-unintegrated: Azure AKS Microsoft Entra ID Integration Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fAYlaHWDJVGIzLgnofzwdETxsqwP2G4R7KAEt44Ku2SqMIiYp2u8WfhWLfX16qRyHBAZZbbc9B0scdoDooaJBSAH1zX6S-Ho0oW3jJQ1K4dALM9U-SNxxMm4Uh1gMzQfZGp4Amhh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure AKS Entra ID
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure Kubernetes Service (AKS) clusters are integrated with Microsoft Entra ID to provide granular access to AKS resources.

## PoC

```yaml
id: azure-aks-entra-id-unintegrated
info:
  name: Azure AKS Microsoft Entra ID Integration Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that your Azure Kubernetes Service (AKS) clusters are integrated with Microsoft Entra ID to provide granular access to AKS resources.
  impact: |
    Without Microsoft Entra ID integration, AKS clusters might lack granular access control, increasing the risk of unauthorized access and potential security breaches.
  remediation: |
    Ensure that each Azure Kubernetes Service (AKS) cluster is configured with Microsoft Entra ID by enabling the integration in the AKS cluster settings.
  reference:
    - https://docs.microsoft.com/en-us/azure/aks/managed-aad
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
      az aks show --name "$name" --resource-group "$resourceGroup" --query 'aadProfile'

    matchers:
      - type: word
        words:
          - ''

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have Microsoft Entra ID integration configured"'
# digest: 490a00463044022042c1426fe55d25e2e62d765b52d8945aa30fcff8cce791b44fb3a4ceb6963b39022056604540f9afc661e646c6ea38b68fee0ccaa2b5418624344ecda1008d6ff161:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-aks-entra-id-unintegrated-azure-aks-microsoft-entra-id-integration-not-configured.yaml`](../../pocs/2025/2025_azure-aks-entra-id-unintegrated-azure-aks-microsoft-entra-id-integration-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-entra-id-unintegrated.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://azurebuddy.online/tips-tricks/intro-nuclei-azure/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/aks/entra-id-control-plane-authentication
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AKS/aks-aad-integration.html
- https://www.azadvertizer.net/azpolicyadvertizer/450d2877-ebea-41e8-b00c-e286317d21bf.html
- https://learn.microsoft.com/en-us/azure/aks/kubernetes-rbac-entra-id
