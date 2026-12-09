---
title: 'azure-aks-api-version-not-latest: Azure AKS Kubernetes API Version Not Latest'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure AKS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-api-version-not-latest.yaml
biupoc_url: https://poc.biu.life/ti/8twU_RBfkreOsC7_ACTT4hqQ9EkhM6cHltVWrxRmhNJgoZgtDrrnemNwNDgSHt2hAlk5y1sNTp8KXLy4uNh9yia7o26RHKn-5pSs4LlDANpUmMuKKlKTs0wflg
references:
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/aks/supported-kubernetes-versions
- https://learn.microsoft.com/en-us/azure/aks/concepts-preview-api-life-cycle
- https://medium.com/the-cloud-corner/deprecated-aks-preview-apis-and-how-to-track-them-down-b4aba91bde75
- https://stackoverflow.com/questions/78230453/how-to-know-if-api-version-upgrade-will-effect-aks-function-or-not
- https://learn.microsoft.com/en-us/azure/aks/stop-cluster-upgrade-api-breaking-changes
- https://github.com/Azure/AKS/releases
- https://learn.microsoft.com/en-us/azure/aks/upgrade-aks-faq
---

# azure-aks-api-version-not-latest: Azure AKS Kubernetes API Version Not Latest

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8twU_RBfkreOsC7_ACTT4hqQ9EkhM6cHltVWrxRmhNJgoZgtDrrnemNwNDgSHt2hAlk5y1sNTp8KXLy4uNh9yia7o26RHKn-5pSs4LlDANpUmMuKKlKTs0wflg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure AKS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

To maximize the benefits of your Azure Kubernetes Service (AKS) clusters, it is important to ensure they are running on the latest Kubernetes version. By doing so, you gain access to new and improved features, as well as the latest security patches. The Kubernetes API upgrade becomes fully available only after it is approved by Microsoft Azure.

## PoC

```yaml
id: azure-aks-api-version-not-latest
info:
  name: Azure AKS Kubernetes API Version Not Latest
  author: princechaddha
  severity: high
  description: |
    To maximize the benefits of your Azure Kubernetes Service (AKS) clusters, it is important to ensure they are running on the latest Kubernetes version. By doing so, you gain access to new and improved features, as well as the latest security patches. The Kubernetes API upgrade becomes fully available only after it is approved by Microsoft Azure.
  impact: |
    Running an older version of Kubernetes can expose the cluster to vulnerabilities and limit access to improved functionality, potentially compromising the security and efficiency of the infrastructure.
  remediation: |
    Upgrade the Kubernetes API version of your AKS clusters by following the Azure documentation to apply the latest approved updates and ensure all clusters are consistently using the most recent version available.
  reference:
    - https://docs.microsoft.com/en-us/azure/aks/upgrade-cluster
  tags: cloud,devops,azure,microsoft,kubernetes,azure-cloud-config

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
      az aks get-upgrades --name "$name" --resource-group "$resourceGroup" --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"upgrades": ['

    extractors:
      - type: dsl
        dsl:
          - 'name + " in resource group " + resourceGroup + " is not on the latest Kubernetes API version"'
# digest: 4a0a00473045022100f8e591559e388107a5389cce39d1a9274ebd6585559994bd0dcbb670348c52b102202db5723f4322ebac8500038a1815b31319d110f78b8206f8b0209de5767a0e94:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-aks-api-version-not-latest-azure-aks-kubernetes-api-version-not-latest.yaml`](../../pocs/2025/2025_azure-aks-api-version-not-latest-azure-aks-kubernetes-api-version-not-latest.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-api-version-not-latest.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/aks/supported-kubernetes-versions
- https://learn.microsoft.com/en-us/azure/aks/concepts-preview-api-life-cycle
- https://medium.com/the-cloud-corner/deprecated-aks-preview-apis-and-how-to-track-them-down-b4aba91bde75
- https://stackoverflow.com/questions/78230453/how-to-know-if-api-version-upgrade-will-effect-aks-function-or-not
- https://learn.microsoft.com/en-us/azure/aks/stop-cluster-upgrade-api-breaking-changes
- https://github.com/Azure/AKS/releases
- https://learn.microsoft.com/en-us/azure/aks/upgrade-aks-faq
