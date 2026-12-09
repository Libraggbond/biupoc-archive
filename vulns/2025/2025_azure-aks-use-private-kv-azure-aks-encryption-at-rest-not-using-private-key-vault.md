---
title: 'azure-aks-use-private-kv: Azure AKS Encryption at Rest Not Using Private Key Vault'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure AKS use private kv
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-use-private-kv.yaml
biupoc_url: https://poc.biu.life/ti/S0S1VTzv7f26ZJuQg3ibifYsdJbmhuyKlJFQdoLesm4hZrkDPs_pQWwTV-x_AH4Uh0t6YlPylMqV56AkQLn0mA0OvSlUVtx4K5NsMdxSyrdIbyzONxhHkJ8LqZ63NH7dna8oQw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-use-private-kv.yaml
- https://learn.microsoft.com/en-us/azure/aks/kms-data-encryption-concepts
- https://learn.microsoft.com/en-us/azure/aks/use-kms-etcd-encryption
- https://learn.microsoft.com/en-us/azure/aks/update-kms-key-vault
- https://learn.microsoft.com/en-us/azure/aks/kms-data-encryption
- https://www.binadox.com/blog/binadox-article-aks-secret-encryption-at-rest/
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://docs.azure.cn/en-us/aks/kms-data-encryption
- https://github.com/Azure/kubernetes-kms/issues/99
---

# azure-aks-use-private-kv: Azure AKS Encryption at Rest Not Using Private Key Vault

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S0S1VTzv7f26ZJuQg3ibifYsdJbmhuyKlJFQdoLesm4hZrkDPs_pQWwTV-x_AH4Uh0t6YlPylMqV56AkQLn0mA0OvSlUVtx4K5NsMdxSyrdIbyzONxhHkJ8LqZ63NH7dna8oQw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure AKS use private kv
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure Kubernetes Service (AKS) clusters are configured with encryption at rest for Kubernetes secrets in etcd using a private Azure Key Vault.

## PoC

```yaml
id: azure-aks-use-private-kv
info:
  name: Azure AKS Encryption at Rest Not Using Private Key Vault
  author: princechaddha
  severity: high
  description: |
    Ensure that your Azure Kubernetes Service (AKS) clusters are configured with encryption at rest for Kubernetes secrets in etcd using a private Azure Key Vault.
  impact: |
    If AKS clusters use a public key vault for secret data encryption, it may expose sensitive data to unauthorized access, leading to potential security risks.
  remediation: |
    Configure your AKS clusters to use private Azure Key Vaults for encryption at rest by setting the 'azureKeyVaultKms.keyVaultNetworkAccess' to 'Private'.
  reference:
    - https://docs.microsoft.com/en-us/azure/aks/developer-best-practices-resource-management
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
      az aks show --name "$name" --resource-group "$resourceGroup" --query 'securityProfile.azureKeyVaultKms.keyVaultNetworkAccess'

    matchers:
      - type: word
        words:
          - "Public"

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not use a private Key Vault for encryption at rest"'
# digest: 4a0a00473045022100f6d65dd9582c77691bbe625af7afaf033939644aa685ca02bb907d904a76af590220371a074db8cc4d1c557d7a19704212e29a67bfb42226955c917d5d5f13f09052:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-aks-use-private-kv-azure-aks-encryption-at-rest-not-using-private-key-vault.yaml`](../../pocs/2025/2025_azure-aks-use-private-kv-azure-aks-encryption-at-rest-not-using-private-key-vault.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-use-private-kv.yaml
- https://learn.microsoft.com/en-us/azure/aks/kms-data-encryption-concepts
- https://learn.microsoft.com/en-us/azure/aks/use-kms-etcd-encryption
- https://learn.microsoft.com/en-us/azure/aks/update-kms-key-vault
- https://learn.microsoft.com/en-us/azure/aks/kms-data-encryption
- https://www.binadox.com/blog/binadox-article-aks-secret-encryption-at-rest/
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://docs.azure.cn/en-us/aks/kms-data-encryption
- https://github.com/Azure/kubernetes-kms/issues/99
