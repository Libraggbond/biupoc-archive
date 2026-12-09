---
title: 'azure-blob-immutable-not-enabled: Azure Blob Immutable Storage Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Blob
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-blob-immutable-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/_cnJb1CQFrPZPajf-MNgzNX3pdczsQbhfvRSJ80_xiVejElUrKt22MhhdUzFp4NMTHniEw66U2AIJzSL9HldHEisZIT8qthTWxAyI62Z_vdA6w
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-blob-immutable-not-enabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/storage/blobs/immutable-storage-overview
- https://learn.microsoft.com/en-us/azure/storage/blobs/immutable-policy-configure-version-scope
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/enable-immutable-blob-storage.html
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/answers/questions/1455582/attempting-to-enable-immutability-support-on-an-ex
---

# azure-blob-immutable-not-enabled: Azure Blob Immutable Storage Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_cnJb1CQFrPZPajf-MNgzNX3pdczsQbhfvRSJ80_xiVejElUrKt22MhhdUzFp4NMTHniEw66U2AIJzSL9HldHEisZIT8qthTWxAyI62Z_vdA6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Blob
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Immutable Blob Storage feature is enabled for Microsoft Azure Storage blob containers that hold sensitive and business-critical information. Immutable Blob Storage enables you to store critical, production data objects in a WORM (Write Once, Read Many) state. This state makes the data non-erasable and non-modifiable for a user-specified time interval. Azure blob objects can be created and read, but not modified or deleted, for the duration of the retention interval configured. The feature supports two types of policies that you can apply to a container for retaining the data within the specified container in a non-modifiable and delete-protected state.

## PoC

```yaml
id: azure-blob-immutable-not-enabled
info:
  name: Azure Blob Immutable Storage Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that Immutable Blob Storage feature is enabled for Microsoft Azure Storage blob containers that hold sensitive and business-critical information. Immutable Blob Storage enables you to store critical, production data objects in a WORM (Write Once, Read Many) state. This state makes the data non-erasable and non-modifiable for a user-specified time interval. Azure blob objects can be created and read, but not modified or deleted, for the duration of the retention interval configured. The feature supports two types of policies that you can apply to a container for retaining the data within the specified container in a non-modifiable and delete-protected state.
  impact: |
    Failure to enable Immutable Blob Storage can result in critical data being modified or deleted, which could lead to regulatory compliance issues and potential data loss.
  remediation: |
    Apply an appropriate time-based immutability policy or a legal hold policy to your Azure Storage blob containers to protect sensitive and business-critical data from being modified or deleted.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/blobs/immutable-storage
  tags: cloud,devops,azure,microsoft,azure-blob-storage,azure-cloud-config

flow: |
  code(1);
  for (let AccountData of iterate(template.accountList)) {
    AccountData = JSON.parse(AccountData);
    set("name", AccountData.Name);
    code(2);
    let containerList = template.code_2_response;
    let ContainerData = JSON.parse(containerList);
    ContainerData.forEach(container => {
      set("currentContainer", JSON.stringify(container));
      javascript(1);
    });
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
      az storage container list --account-name "$name" --query '[*].{"ContainerName":name, "TimeBasedRetentionPolicy":properties.hasImmutabilityPolicy, "LegalHoldPolicy": properties.hasLegalHold}'

javascript:
  - code: |
          let container = JSON.parse(template.currentContainer);
          if (!container.TimeBasedRetentionPolicy && !container.LegalHoldPolicy) {
            let result = `Blob container '${container.ContainerName}' in account '${template.name}' does not have Immutable Blob Storage enabled.`;
            Export(result);
          }
    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a004730450221008238a65d5a0f07792f5e75c01d2b12172865284634587fd4654015fe85fed0b30220731daff88762d3a5ee80c00576bf4ede511d06fd31f784891b0d7a91b04e0f5d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-blob-immutable-not-enabled-azure-blob-immutable-storage-not-enabled.yaml`](../../pocs/2025/2025_azure-blob-immutable-not-enabled-azure-blob-immutable-storage-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-blob-immutable-not-enabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/storage/blobs/immutable-storage-overview
- https://learn.microsoft.com/en-us/azure/storage/blobs/immutable-policy-configure-version-scope
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/enable-immutable-blob-storage.html
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/answers/questions/1455582/attempting-to-enable-immutability-support-on-an-ex
