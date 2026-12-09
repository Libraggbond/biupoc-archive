---
title: 'azure-storage-cmk-not-used: Azure Storage Account Not Using CMK'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: azure storage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-cmk-not-used.yaml
biupoc_url: https://poc.biu.life/ti/QUYFJzgvXptl85lbqGTDpltYKbRHiOCwdF9O23XQYI1JCTjdU36F78ZOVr5-KlbyDg8-DdQhvrcrtsJ3l0WilCrj1qtQHMiBCW9un-oBTVs
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-cmk-not-used.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/cmk-encryption.html
- https://learn.microsoft.com/en-us/azure/storage/common/customer-managed-keys-overview
- https://www.azadvertizer.net/azpolicyadvertizer/6fac406b-40ca-413b-bf8e-0bf964659c25.html
- https://orca.security/resources/blog/azure-storage-accounts-customer-managed-keys-encryption-is-disabled/
---

# azure-storage-cmk-not-used: Azure Storage Account Not Using CMK

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QUYFJzgvXptl85lbqGTDpltYKbRHiOCwdF9O23XQYI1JCTjdU36F78ZOVr5-KlbyDg8-DdQhvrcrtsJ3l0WilCrj1qtQHMiBCW9un-oBTVs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：azure storage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure Storage accounts are using Customer Managed Keys (CMKs) instead of Microsoft Managed Keys (i.e., default keys used by Microsoft Azure for data encryption), in order to have more granular control over your Azure Storage data encryption and decryption process.

## PoC

```yaml
id: azure-storage-cmk-not-used
info:
  name: Azure Storage Account Not Using CMK
  author: princechaddha
  severity: high
  description: |
    Ensure that your Microsoft Azure Storage accounts are using Customer Managed Keys (CMKs) instead of Microsoft Managed Keys (i.e., default keys used by Microsoft Azure for data encryption), in order to have more granular control over your Azure Storage data encryption and decryption process.
  impact: |
    Not using Customer Managed Keys can limit your control over data encryption and decryption processes, potentially leading to security vulnerabilities.
  remediation: |
    Configure your Azure Storage accounts to use Customer Managed Keys for data encryption to enhance security and control.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-encryption-keys-manage?tabs=portal
  tags: cloud,devops,azure,microsoft,azure-storage,azure-cloud-config

flow: |
  code(1);
  for (let accountData of iterate(template.accountList)) {
    accountData = JSON.parse(accountData);
    set("name", accountData.Name);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az storage account list --query '[*].{"Name":name}'

    extractors:
      - type: json
        name: accountList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az storage account show --name "$name" --query 'encryption.keyVaultProperties.keyName'

    matchers:
      - type: word
        words:
          - ''

    extractors:
      - type: dsl
        dsl:
          - '"Storage account " + name + " is not using CMKs for encryption"'
# digest: 4b0a00483046022100da77e67ad93462bef304f54f2367ef2cd32d05e7ce99b37762f97f1efae8de860221008dfa2f250c5eb66d8cd45d1321c69bc74a83d604a11750d252cf9a5ee11e3925:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-cmk-not-used-azure-storage-account-not-using-cmk.yaml`](../../pocs/2025/2025_azure-storage-cmk-not-used-azure-storage-account-not-using-cmk.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-cmk-not-used.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/cmk-encryption.html
- https://learn.microsoft.com/en-us/azure/storage/common/customer-managed-keys-overview
- https://www.azadvertizer.net/azpolicyadvertizer/6fac406b-40ca-413b-bf8e-0bf964659c25.html
- https://orca.security/resources/blog/azure-storage-accounts-customer-managed-keys-encryption-is-disabled/
