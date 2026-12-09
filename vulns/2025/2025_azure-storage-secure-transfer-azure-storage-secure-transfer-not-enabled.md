---
title: 'azure-storage-secure-transfer: Azure Storage Secure Transfer Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Storage Secure Transfer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-secure-transfer.yaml
biupoc_url: https://poc.biu.life/ti/wv0rLpoV1udlYPNbYxdOR_UCcaEawkI1LUaq4BbgQ-i6EALFdrxpl185-156YN3j2SgOYVm4E20dpgXkyzYamQ0sX5sdjWTJWHPCZ2wa
references:
- https://learn.microsoft.com/en-us/azure/storage/common/storage-require-secure-transfer
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/secure-transfer-required.html
- https://www.azadvertizer.net/azpolicyadvertizer/404c3081-a854-4457-ae30-26a93ef643f9.html
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:9db97098ce03a53530368b93b5014e16
- https://stackoverflow.com/questions/58090596/check-if-secure-transfer-is-enabled-in-azure-storage-account
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/ensure-that-storage-account-enables-secure-transfer
- https://arunprakashpj.medium.com/secure-transfer-required-nfs-on-azure-4f865b0ac81e
- https://azure.microsoft.com/en-us/blog/secure-transfer-required-is-available-in-azure-storage-account/
- https://docs.datadoghq.com/security/default_rules/bdn-uvn-jrd/
- https://github.com/Azure/AKS/issues/5230
---

# azure-storage-secure-transfer: Azure Storage Secure Transfer Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wv0rLpoV1udlYPNbYxdOR_UCcaEawkI1LUaq4BbgQ-i6EALFdrxpl185-156YN3j2SgOYVm4E20dpgXkyzYamQ0sX5sdjWTJWHPCZ2wa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Storage Secure Transfer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all data transferred between clients and your Azure Storage account is encrypted using the HTTPS protocol. A Microsoft Azure Storage account contains data objects such as files, blobs, queues, tables, and disks. The storage account provides a unique namespace for your Azure Storage data that is accessible from anywhere in the world over HTTP/HTTPS. All data stored within your Azure Storage account is secure, scalable, durable, and highly available.

## PoC

```yaml
id: azure-storage-secure-transfer
info:
  name: Azure Storage Secure Transfer Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that all data transferred between clients and your Azure Storage account is encrypted using the HTTPS protocol. A Microsoft Azure Storage account contains data objects such as files, blobs, queues, tables, and disks. The storage account provides a unique namespace for your Azure Storage data that is accessible from anywhere in the world over HTTP/HTTPS. All data stored within your Azure Storage account is secure, scalable, durable, and highly available.
  impact: |
    If HTTPS is not enforced, data in transit between clients and Azure Storage resources (files, blobs, queues, tables, and disks) may be transmitted unencrypted, exposing it to potential interception and tampering.
  remediation: |
    Enable "Secure transfer required" in your Azure Storage account settings to enforce HTTPS traffic only, ensuring all data in transit is encrypted.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-require-secure-transfer
  tags: cloud,devops,azure,microsoft,azure-storage,azure-cloud-config

flow: |
  code(1);
  for (let StorageAccount of iterate(template.storageAccounts)) {
    StorageAccount = JSON.parse(StorageAccount);
    set("name", StorageAccount.Name);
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
        name: storageAccounts
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az storage account show --name "$name" --query 'enableHttpsTrafficOnly'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - 'name + " storage account does not have secure transfer enabled"'
# digest: 4b0a00483046022100d22815783488b3c49f0666a2e0feeb557bff60070e17503b394c7ac1c57dd4af022100da609cc091baad1b6419194da7643d798618bf0373f78884bbc521d792a74060:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-secure-transfer-azure-storage-secure-transfer-not-enabled.yaml`](../../pocs/2025/2025_azure-storage-secure-transfer-azure-storage-secure-transfer-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-secure-transfer.yaml
- https://learn.microsoft.com/en-us/azure/storage/common/storage-require-secure-transfer
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/secure-transfer-required.html
- https://www.azadvertizer.net/azpolicyadvertizer/404c3081-a854-4457-ae30-26a93ef643f9.html
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:9db97098ce03a53530368b93b5014e16
- https://stackoverflow.com/questions/58090596/check-if-secure-transfer-is-enabled-in-azure-storage-account
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/ensure-that-storage-account-enables-secure-transfer
- https://arunprakashpj.medium.com/secure-transfer-required-nfs-on-azure-4f865b0ac81e
- https://azure.microsoft.com/en-us/blog/secure-transfer-required-is-available-in-azure-storage-account/
- https://docs.datadoghq.com/security/default_rules/bdn-uvn-jrd/
- https://github.com/Azure/AKS/issues/5230
