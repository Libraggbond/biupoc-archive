---
title: 'azure-blob-anonymous-access-disabled: Azure Blob Anonymous Access Disabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Blob Anonymous Access Disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-blob-anonymous-access-disabled.yaml
biupoc_url: https://poc.biu.life/ti/4jex4a_Rbcy-2HS_1CEMmGbWQ5vymqKWBFMDgoRD7b5SqlQydf-wQ6lfuZRVgCYUzCLlv11kNxkLwdlhQHQHyMDJYpUEjbRVzyZp-wF3oQzJ
references:
- https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-prevent
- https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-configure
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.1.0_L1.audit:3b0b1bc26bc249ffca9403ad61f211c5
- https://learn.microsoft.com/en-us/answers/questions/2277366/origin-(blob-storage)-has-allow-blob-anonymous-acc
- https://www.binadox.com/blog/binadox-article-disable-anonymous-access-to-blob-containers/
- https://github.com/cloud-custodian/cloud-custodian/issues/9914
- https://stackoverflow.com/questions/78340604/how-to-access-azure-blob-storage-with-disabled-anonymous-access-without-azure-fr
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/disable-anonymous-access-to-blob-containers.html
- https://www.azadvertizer.net/azpolicyadvertizer/f4ac74bb-59d1-42ee-a7fb-e9b9f525fb03.html
- https://braropad.medium.com/azure-pentesting-exploiting-the-anonymous-access-to-the-blob-storage-draft-english-d80f3831a590
---

# azure-blob-anonymous-access-disabled: Azure Blob Anonymous Access Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4jex4a_Rbcy-2HS_1CEMmGbWQ5vymqKWBFMDgoRD7b5SqlQydf-wQ6lfuZRVgCYUzCLlv11kNxkLwdlhQHQHyMDJYpUEjbRVzyZp-wF3oQzJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Blob Anonymous Access Disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that public (anonymous) access is disabled for all the blob containers available within your Microsoft Azure storage accounts in order to protect your data against unauthorized access. Disabling public access at the storage account level overrides the public access setting configured for the individual blob containers in that storage account.

## PoC

```yaml
id: azure-blob-anonymous-access-disabled
info:
  name: Azure Blob Anonymous Access Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that public (anonymous) access is disabled for all the blob containers available within your Microsoft Azure storage accounts in order to protect your data against unauthorized access. Disabling public access at the storage account level overrides the public access setting configured for the individual blob containers in that storage account.
  impact: |
    If the storage account show command output returns true, the container and blob data can be read by anonymous users, therefore, the public access to the blob containers in the selected Azure storage account is not disabled.
  remediation: |
    Disable public (anonymous) access to all blob containers in Azure storage accounts to protect your data against unauthorized access.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-prevent
  tags: cloud,devops,azure,microsoft,azure-storage,azure-cloud-config

flow: |
  code(1);
  for (let StorageAccount of iterate(template.storageAccountIds)) {
    set("ids", StorageAccount);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az storage account list --query '[*].id'

    extractors:
      - type: json
        name: storageAccountIds
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az storage account show --ids "$ids" --query allowBlobPublicAccess

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'true'

    extractors:
      - type: dsl
        dsl:
          - 'ids + " is not disabling anonymous blob access"'
# digest: 4a0a004730450220568a8b05de8baf2554dd90fd84e356675359e794782f456e6f58ad4b5801af02022100a2f52ca38bc9f1a0cca7c7f5ca1cebfa18b63a5123d15eed4d5c19f75597b561:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-blob-anonymous-access-disabled-azure-blob-anonymous-access-disabled.yaml`](../../pocs/2025/2025_azure-blob-anonymous-access-disabled-azure-blob-anonymous-access-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-blob-anonymous-access-disabled.yaml
- https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-prevent
- https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-configure
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.1.0_L1.audit:3b0b1bc26bc249ffca9403ad61f211c5
- https://learn.microsoft.com/en-us/answers/questions/2277366/origin-(blob-storage)-has-allow-blob-anonymous-acc
- https://www.binadox.com/blog/binadox-article-disable-anonymous-access-to-blob-containers/
- https://github.com/cloud-custodian/cloud-custodian/issues/9914
- https://stackoverflow.com/questions/78340604/how-to-access-azure-blob-storage-with-disabled-anonymous-access-without-azure-fr
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/disable-anonymous-access-to-blob-containers.html
- https://www.azadvertizer.net/azpolicyadvertizer/f4ac74bb-59d1-42ee-a7fb-e9b9f525fb03.html
- https://braropad.medium.com/azure-pentesting-exploiting-the-anonymous-access-to-the-blob-storage-draft-english-d80f3831a590
