---
title: 'azure-storage-byok-not-used: Azure Storage Account Not Using BYOK'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Storage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-byok-not-used.yaml
biupoc_url: https://poc.biu.life/ti/Gp_K2Twt0lvJQCQ550qawzcTnuDC0ZZVdG0Wsc3GwtcZX7P9zRtvt_pvd4vq1XGouYHkVrkRrnKvGmMN5yFGvOA-VQeoZcXzRFgOmO039Fh60A
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/storage-accounts-encrypted-with-byok.html
- https://learn.microsoft.com/en-us/azure/storage/common/policy-reference
- https://github.com/projectdiscovery/nuclei-templates
- https://zimmergren.net/getting-started-with-byok-in-azure-storage/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L2_v1.3.1.audit:bb34202ecc48b47dbd04a43d66b1982e
- https://www.binadox.com/blog/binadox-article-storage-accounts-encrypted-with-byok/
- https://learn.microsoft.com/en-us/troubleshoot/azure/azure-kubernetes/storage/troubleshoot-common-bring-your-own-key-issues
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-storage-byok-not-used: Azure Storage Account Not Using BYOK

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Gp_K2Twt0lvJQCQ550qawzcTnuDC0ZZVdG0Wsc3GwtcZX7P9zRtvt_pvd4vq1XGouYHkVrkRrnKvGmMN5yFGvOA-VQeoZcXzRFgOmO039Fh60A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Storage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure Storage accounts are using customer-managed keys (also known as Bring Your Own Keys - BYOKs) instead of service-managed keys (default keys used by Microsoft Azure for data encryption), in order to have a more granular control over your Azure Storage data encryption and decryption process.

## PoC

```yaml
id: azure-storage-byok-not-used
info:
  name: Azure Storage Account Not Using BYOK
  author: princechaddha
  severity: high
  description: |
    Ensure that your Azure Storage accounts are using customer-managed keys (also known as Bring Your Own Keys - BYOKs) instead of service-managed keys (default keys used by Microsoft Azure for data encryption), in order to have a more granular control over your Azure Storage data encryption and decryption process.
  impact: |
    Not using BYOK for data encryption in Azure Storage accounts can limit your control over the encryption keys and may not comply with certain regulatory requirements.
  remediation: |
    Configure your Azure Storage accounts to use customer-managed keys (BYOK) for data encryption to ensure compliance and enhanced security.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-encryption-keys-manage
  tags: cloud,devops,azure,microsoft,storage,azure-cloud-config

flow: |
  code(1);
  for (let StorageData of iterate(template.storageList)) {
    StorageData = JSON.parse(StorageData);
    set("name", StorageData.Name);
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
        name: storageList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az storage account show --name "$name" --query 'encryption.keyVaultProperties.keyName' --output json

    matchers:
      - type: word
        words:
          - ''

    extractors:
      - type: dsl
        dsl:
          - 'name + " Storage Account is not using BYOK"'
# digest: 4a0a00473045022070c8f774c3749a3835b4b35324a83b87fb5cb2f479cb5528f181998e6caa9935022100f504b4196ef4ffd4aa26e10b56530260ecdcb6592afeda757d7acaf9b9889080:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-byok-not-used-azure-storage-account-not-using-byok.yaml`](../../pocs/2025/2025_azure-storage-byok-not-used-azure-storage-account-not-using-byok.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-byok-not-used.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/storage-accounts-encrypted-with-byok.html
- https://learn.microsoft.com/en-us/azure/storage/common/policy-reference
- https://github.com/projectdiscovery/nuclei-templates
- https://zimmergren.net/getting-started-with-byok-in-azure-storage/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L2_v1.3.1.audit:bb34202ecc48b47dbd04a43d66b1982e
- https://www.binadox.com/blog/binadox-article-storage-accounts-encrypted-with-byok/
- https://learn.microsoft.com/en-us/troubleshoot/azure/azure-kubernetes/storage/troubleshoot-common-bring-your-own-key-issues
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
