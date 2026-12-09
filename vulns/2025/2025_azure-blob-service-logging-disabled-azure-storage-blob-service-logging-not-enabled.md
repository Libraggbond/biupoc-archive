---
title: 'azure-blob-service-logging-disabled: Azure Storage Blob Service Logging Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Blob Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-blob-service-logging-disabled.yaml
biupoc_url: https://poc.biu.life/ti/NWvwIofCnhoHxz4P_i24E4WyjyR_KoWF_9CH-7yvKEnYIFqwhyB5WxxebWdC9I44QMyzcmWS6ZU78cYE-r1criZ9bxiDagHdzoE4XcWzzLQQzPBg9oBfLVkC7URV
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-logging-policies/ensure-storage-logging-is-enabled-for-blob-service-for-read-requests
- https://learn.microsoft.com/en-us/azure/storage/common/manage-storage-analytics-logs
- https://avd.aquasec.com/misconfig/azure/storage-accounts/storage-account-blob-service-logging-enabled/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L2.audit:c4152dcdb1ef0b1d25823f36657ac22b
- https://github.com/bridgecrewio/checkov/issues/5407
- https://learn.microsoft.com/en-us/answers/questions/783468/how-to-enable-storage-account-logging-for-blobs-ta
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://support.icompaas.com/support/solutions/articles/62000229863-ensure-storage-logging-is-enabled-for-blob-service-for-read-write-and-delete-requests
- https://www.sqlshack.com/enable-azure-storage-diagnostics-storage-metrics-and-storage-logging/
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-and-analyze-azure-storage-diagnostic-logs/view
---

# azure-blob-service-logging-disabled: Azure Storage Blob Service Logging Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NWvwIofCnhoHxz4P_i24E4WyjyR_KoWF_9CH-7yvKEnYIFqwhyB5WxxebWdC9I44QMyzcmWS6ZU78cYE-r1criZ9bxiDagHdzoE4XcWzzLQQzPBg9oBfLVkC7URV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Blob Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Azure Storage Blob service logging is enabled for read, write, and delete requests. The Storage Blob service provides scalable, cost-efficient objective storage in the Azure cloud. Storage logging is performed server-side and allows details for both successful and failed requests to be recorded in the associated storage account. These logs contain the following information about the individual requests: timing information such as start time, end-to-end latency, server latency, authentication details, concurrency information, and the size of the request/response.

## PoC

```yaml
id: azure-blob-service-logging-disabled
info:
  name: Azure Storage Blob Service Logging Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Azure Storage Blob service logging is enabled for read, write, and delete requests. The Storage Blob service provides scalable, cost-efficient objective storage in the Azure cloud. Storage logging is performed server-side and allows details for both successful and failed requests to be recorded in the associated storage account. These logs contain the following information about the individual requests: timing information such as start time, end-to-end latency, server latency, authentication details, concurrency information, and the size of the request/response.
  impact: |
    Not enabling logging for read, write, and delete operations on Azure Storage Blob can prevent tracking of data access and manipulation, thus reducing the ability to diagnose issues or detect breaches.
  remediation: |
    Enable logging for the Azure Storage Blob service by setting the 'read', 'write', and 'delete' attributes to true in the storage account settings.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-analytics-logging
  tags: cloud,devops,azure,microsoft,azure-storage,azure-cloud-config

flow: |
  code(1);
  for (let AccountData of iterate(template.accountList)) {
    AccountData = JSON.parse(AccountData);
    set("name", AccountData.name);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az storage account list --query '[*].{"name":name}'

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
      az storage logging show --services b --account-name "$name" --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"delete": false'
          - '"read": false'
          - '"write": false'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'name + " has logging disabled for read, write, and delete operations."'
# digest: 4a0a00473045022100c394caed7f78a244e8a3df41a5a285ea8f3157716053bc038449ecc110b14165022044ae0c364a621cbbb58924b1625d20bb2d5e1c95151d4951f77f85955a55063e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-blob-service-logging-disabled-azure-storage-blob-service-logging-not-enabled.yaml`](../../pocs/2025/2025_azure-blob-service-logging-disabled-azure-storage-blob-service-logging-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-blob-service-logging-disabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-logging-policies/ensure-storage-logging-is-enabled-for-blob-service-for-read-requests
- https://learn.microsoft.com/en-us/azure/storage/common/manage-storage-analytics-logs
- https://avd.aquasec.com/misconfig/azure/storage-accounts/storage-account-blob-service-logging-enabled/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L2.audit:c4152dcdb1ef0b1d25823f36657ac22b
- https://github.com/bridgecrewio/checkov/issues/5407
- https://learn.microsoft.com/en-us/answers/questions/783468/how-to-enable-storage-account-logging-for-blobs-ta
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://support.icompaas.com/support/solutions/articles/62000229863-ensure-storage-logging-is-enabled-for-blob-service-for-read-write-and-delete-requests
- https://www.sqlshack.com/enable-azure-storage-diagnostics-storage-metrics-and-storage-logging/
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-and-analyze-azure-storage-diagnostic-logs/view
