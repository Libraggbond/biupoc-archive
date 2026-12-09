---
title: 'azure-blob-soft-delete-disabled: Azure Blob Storage Soft Delete Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Blob
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-blob-soft-delete-disabled.yaml
biupoc_url: https://poc.biu.life/ti/FmMkfoz8Zw8K9JICKm2CSoqbI-ncafc0TWrZZ97dPNzN88QTN0MZRSbYHMNiresXXxZn5GyGbbOKeULjy3r5a8fNapq-zy09C-JkJwOFIFfH-kq10XBcG1A
references:
- https://learn.microsoft.com/en-us/azure/storage/blobs/soft-delete-blob-enable
- https://orca.security/resources/blog/soft-delete-is-disabled-for-blobs-in-azure-storage-account/
- https://learn.microsoft.com/en-us/answers/questions/2115726/how-to-disable-the-azure-storage-account-container
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azure-2-38
- https://stackoverflow.com/questions/77438812/can-i-still-list-deleted-blob-if-blob-soft-delete-is-disabled
- https://cloud-kb.sentinelone.com/blobs-soft-deletion-disabled
- https://docs.azure.cn/en-us/storage/blobs/soft-delete-blob-overview
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
---

# azure-blob-soft-delete-disabled: Azure Blob Storage Soft Delete Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FmMkfoz8Zw8K9JICKm2CSoqbI-ncafc0TWrZZ97dPNzN88QTN0MZRSbYHMNiresXXxZn5GyGbbOKeULjy3r5a8fNapq-zy09C-JkJwOFIFfH-kq10XBcG1A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Blob
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Soft Delete feature is enabled for all your Microsoft Azure Storage blob objects (blobs and snapshots). Soft Delete enables you to save and recover blob data in case your Azure Storage blobs or blob snapshots are deleted. This extra layer of protection also extends to the Microsoft Azure blob data that is erased as the result of an overwrite operation. With Soft Delete feature enabled, when blob objects are deleted, they are transitioned to a soft deleted state instead of being permanently erased. When blob objects are overwritten, soft deleted snapshots are created to save the state of the overwritten blob data.

## PoC

```yaml
id: azure-blob-soft-delete-disabled
info:
  name: Azure Blob Storage Soft Delete Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Soft Delete feature is enabled for all your Microsoft Azure Storage blob objects (blobs and snapshots). Soft Delete enables you to save and recover blob data in case your Azure Storage blobs or blob snapshots are deleted. This extra layer of protection also extends to the Microsoft Azure blob data that is erased as the result of an overwrite operation. With Soft Delete feature enabled, when blob objects are deleted, they are transitioned to a soft deleted state instead of being permanently erased. When blob objects are overwritten, soft deleted snapshots are created to save the state of the overwritten blob data.
  impact: |
    Not having Soft Delete enabled can lead to permanent loss of blob data which cannot be recovered, leading to potential data breaches and compliance issues.
  remediation: |
    Enable the Soft Delete feature for all blob storage accounts via the Azure Portal or using Azure CLI commands to ensure data is recoverable even after deletion or overwriting.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/blobs/soft-delete-overview
  tags: cloud,devops,azure,microsoft,blob-storage,azure-cloud-config

flow: |
  code(1);
  for (let storageAccount of iterate(template.storageAccountNames)) {
    storageAccount = JSON.parse(storageAccount);
    set("name", storageAccount.Name);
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
        name: storageAccountNames
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az storage blob service-properties delete-policy show --account-name "$name" --output json --query 'enabled'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - 'name + " blob storage does not have Soft Delete enabled"'
# digest: 4a0a0047304502210082ad860c75907b971b496d685af667a30184facd2ad6ba15a5922407666b193e022025e8347950124fe15ebba20460d505d60b3fb0b74bc70f7e965f5f97cf6fc891:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-blob-soft-delete-disabled-azure-blob-storage-soft-delete-not-enabled.yaml`](../../pocs/2025/2025_azure-blob-soft-delete-disabled-azure-blob-storage-soft-delete-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-blob-soft-delete-disabled.yaml
- https://learn.microsoft.com/en-us/azure/storage/blobs/soft-delete-blob-enable
- https://orca.security/resources/blog/soft-delete-is-disabled-for-blobs-in-azure-storage-account/
- https://learn.microsoft.com/en-us/answers/questions/2115726/how-to-disable-the-azure-storage-account-container
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azure-2-38
- https://stackoverflow.com/questions/77438812/can-i-still-list-deleted-blob-if-blob-soft-delete-is-disabled
- https://cloud-kb.sentinelone.com/blobs-soft-deletion-disabled
- https://docs.azure.cn/en-us/storage/blobs/soft-delete-blob-overview
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
