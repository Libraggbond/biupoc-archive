---
title: 'azure-storage-blob-public-access: Azure Storage Blob Public Access Not Disabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Storage Blob Public Access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-blob-public-access.yaml
biupoc_url: https://poc.biu.life/ti/E-LMz0biTfoS6qMxz2fpMWk4uVqScdZb2vgdjYCrS8vKrOcAzu5CLvSp-nLzO2ZzWYG-MoZfUtP9_PEFplXRi4JWgZE5jzoystUP0bSTH1keu7LR1uSSkmSt
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-configure
- https://techcommunity.microsoft.com/blog/azurepaasblog/public-access-is-not-permitted-on-this-storage-account/3521288
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v1.5.0_L1.audit:79750e100b0dc4dc619c1553fabf8872
- https://learn.microsoft.com/en-us/answers/questions/1850106/resolving-public-access-is-not-permitted-on-this-s
- https://isc.sans.edu/diary/26786
- https://support.icompaas.com/support/solutions/articles/62000219786-ensure-that-public-access-level-is-disabled-for-storage-accounts-with-blob-containers-automated-
- https://orca.security/resources/blog/data-risk-azure-blob-container-publicly-accessible/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/azr-networking-190
- https://www.cloudthat.com/resources/blog/a-guide-to-prevent-public-access-to-azure-blob-storage
- https://stackoverflow.com/questions/73741756/disabling-allow-public-blob-access-using-terraform
- https://www.azadvertizer.net/azpolicyadvertizer/4fa4b6c0-31ca-4c0d-b10d-24b96f62a751.html
---

# azure-storage-blob-public-access: Azure Storage Blob Public Access Not Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E-LMz0biTfoS6qMxz2fpMWk4uVqScdZb2vgdjYCrS8vKrOcAzu5CLvSp-nLzO2ZzWYG-MoZfUtP9_PEFplXRi4JWgZE5jzoystUP0bSTH1keu7LR1uSSkmSt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Storage Blob Public Access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that public (anonymous) access is disabled for all the blob containers available within your Microsoft Azure storage accounts in order to protect your data against unauthorized access. Disabling public access at the storage account level overrides the public access setting configured for the individual blob containers in that storage account.

## PoC

```yaml
id: azure-storage-blob-public-access
info:
  name: Azure Storage Blob Public Access Not Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that public (anonymous) access is disabled for all the blob containers available within your Microsoft Azure storage accounts in order to protect your data against unauthorized access. Disabling public access at the storage account level overrides the public access setting configured for the individual blob containers in that storage account.
  impact: |
    If public access is not disabled, blob containers can be accessed by anyone, potentially exposing sensitive data to unauthorized users.
  remediation: |
    Disable public access to all storage accounts containing blob containers to prevent unauthorized data access.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-disallow-access
  tags: cloud,devops,azure,microsoft,storage,azure-cloud-config

flow: |
  code(1);
  for (let AccountData of iterate(template.accountList)) {
    set("ids", AccountData);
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
        name: accountList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az storage account show --ids "$ids" --query 'allowBlobPublicAccess'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'true'

    extractors:
      - type: dsl
        dsl:
          - 'ids + " has public access enabled"'
# digest: 490a0046304402200a4647bd2fcbf10578588b6759a03e7c950b6dd1097956c795e10ed117bdc765022051b5ccfe57bd9dbe49c43aba85f04b56ed99c6b7e1636cac6faeb80ba691dc7d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-blob-public-access-azure-storage-blob-public-access-not-disabled.yaml`](../../pocs/2025/2025_azure-storage-blob-public-access-azure-storage-blob-public-access-not-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-blob-public-access.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-configure
- https://techcommunity.microsoft.com/blog/azurepaasblog/public-access-is-not-permitted-on-this-storage-account/3521288
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v1.5.0_L1.audit:79750e100b0dc4dc619c1553fabf8872
- https://learn.microsoft.com/en-us/answers/questions/1850106/resolving-public-access-is-not-permitted-on-this-s
- https://isc.sans.edu/diary/26786
- https://support.icompaas.com/support/solutions/articles/62000219786-ensure-that-public-access-level-is-disabled-for-storage-accounts-with-blob-containers-automated-
- https://orca.security/resources/blog/data-risk-azure-blob-container-publicly-accessible/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/azr-networking-190
- https://www.cloudthat.com/resources/blog/a-guide-to-prevent-public-access-to-azure-blob-storage
- https://stackoverflow.com/questions/73741756/disabling-allow-public-blob-access-using-terraform
- https://www.azadvertizer.net/azpolicyadvertizer/4fa4b6c0-31ca-4c0d-b10d-24b96f62a751.html
