---
title: 'azure-aks-cni-not-configured: Azure AKS Not Using CNI Mode'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure AKS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-cni-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/2FifKH1n5vMQMX34VUUbOa74tliFTkrdDyUh3RmNCeMnROBF4QLSG-yb3ferb694kgAmO4a0SVPTQDNvk4W1SbwF9e65na0pwNjr8z4J
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-cni-not-configured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://azurebuddy.online/tips-tricks/intro-nuclei-azure/
- https://learn.microsoft.com/en-us/azure/aks/configure-azure-cni
- https://github.com/hashicorp/terraform-provider-azurerm/issues/15663
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azure-2-29
- https://learn.microsoft.com/en-us/azure/aks/azure-cni-overlay
- https://oneuptime.com/blog/post/2026-02-16-how-to-configure-aks-with-bring-your-own-cni-plugin-for-custom-networking-solutions/view
---

# azure-aks-cni-not-configured: Azure AKS Not Using CNI Mode

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2FifKH1n5vMQMX34VUUbOa74tliFTkrdDyUh3RmNCeMnROBF4QLSG-yb3ferb694kgAmO4a0SVPTQDNvk4W1SbwF9e65na0pwNjr8z4J) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure AKS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Azure Kubernetes Service (AKS) clusters are configured to use the Azure Container Networking Interface (CNI) mode instead of the default Kubenet networking mode to enhance the segregation of resources and controls in an enterprise environment.

## PoC

```yaml
id: azure-aks-cni-not-configured
info:
  name: Azure AKS Not Using CNI Mode
  author: princechaddha
  severity: medium
  description: |
    Ensure that Azure Kubernetes Service (AKS) clusters are configured to use the Azure Container Networking Interface (CNI) mode instead of the default Kubenet networking mode to enhance the segregation of resources and controls in an enterprise environment.
  impact: |
    Using the default Kubenet networking mode instead of Azure CNI can lead to less efficient resource control and segregation, which might pose a risk to enterprise environments.
  remediation: |
    Configure AKS clusters to use Azure CNI by setting the networkProfile.networkPlugin to 'azure' during AKS cluster setup or update the existing AKS clusters to use Azure CNI.
  reference:
    - https://docs.microsoft.com/en-us/azure/aks/configure-azure-cni
  tags: cloud,devops,azure,microsoft,aks,azure-cloud-config

flow: |
  code(1);
  for (let clusterData of iterate(template.clusterList)) {
    clusterData = JSON.parse(clusterData);
    set("name", clusterData.name);
    set("resourceGroup", clusterData.resourceGroup);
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
      az aks show --name "$name" --resource-group "$resourceGroup" --query 'networkProfile.networkPlugin'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "kubenet"

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " is using Kubenet instead of Azure CNI"'
# digest: 4b0a00483046022100976ed26282af3bb3df2a13dd5709bfd2267d1ebaf17ac7e2effef69408e3e175022100d76978276f284fcd0e6f56c0baba82816f7dd847a9cdbd4f708a782c686f90ab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-aks-cni-not-configured-azure-aks-not-using-cni-mode.yaml`](../../pocs/2025/2025_azure-aks-cni-not-configured-azure-aks-not-using-cni-mode.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-cni-not-configured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://azurebuddy.online/tips-tricks/intro-nuclei-azure/
- https://learn.microsoft.com/en-us/azure/aks/configure-azure-cni
- https://github.com/hashicorp/terraform-provider-azurerm/issues/15663
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azure-2-29
- https://learn.microsoft.com/en-us/azure/aks/azure-cni-overlay
- https://oneuptime.com/blog/post/2026-02-16-how-to-configure-aks-with-bring-your-own-cni-plugin-for-custom-networking-solutions/view
