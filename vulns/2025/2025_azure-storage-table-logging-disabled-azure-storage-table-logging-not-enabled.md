---
title: 'azure-storage-table-logging-disabled: Azure Storage Table Logging Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Storage Table
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-table-logging-disabled.yaml
biupoc_url: https://poc.biu.life/ti/fLYPWbLFE_r5AyvMZbQKF6hKViv24GGv8RA6tPYjwmEn_2WyOkMGpJFN6KAohxNAYVmDrKTGbLqjl5oOvlxlOvMMfzCl9fDvPzdtVt3kxof-isM
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-logging-policies/ensure-storage-logging-is-enabled-for-table-service-for-read-requests
- https://www.binadox.com/blog/binadox-article-storage-table-service-logging/
- https://learn.microsoft.com/en-us/answers/questions/783468/how-to-enable-storage-account-logging-for-blobs-ta
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.1.0_L2.audit:c729d5bb65cb98fca9e1b8f918992b92
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/storage-table-service-logging.html
- https://learn.microsoft.com/en-us/azure/storage/common/manage-storage-analytics-logs
- https://docs.azure.cn/en-us/storage/common/storage-analytics-logging
- https://support.icompaas.com/support/solutions/articles/62000229868-ensure-storage-logging-is-enabled-for-table-service-for-read-write-and-delete-requests-
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v3.0.0_L2.audit:0c9911dc390522a6ae688670115aa6bc
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-storage-table-logging-disabled: Azure Storage Table Logging Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fLYPWbLFE_r5AyvMZbQKF6hKViv24GGv8RA6tPYjwmEn_2WyOkMGpJFN6KAohxNAYVmDrKTGbLqjl5oOvlxlOvMMfzCl9fDvPzdtVt3kxof-isM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Storage Table
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Azure Storage Table service logging is enabled for read, write, and delete requests. The Azure Storage Table service stores structured NoSQL data in the cloud, providing a key/attribute store with a schema-less design. Storage logging is performed server-side and allows details for both successful and failed requests to be recorded in the associated storage account.

## PoC

```yaml
id: azure-storage-table-logging-disabled
info:
  name: Azure Storage Table Logging Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Azure Storage Table service logging is enabled for read, write, and delete requests. The Azure Storage Table service stores structured NoSQL data in the cloud, providing a key/attribute store with a schema-less design. Storage logging is performed server-side and allows details for both successful and failed requests to be recorded in the associated storage account.
  impact: |
    Failing to enable logging for the Azure Storage Table service can prevent tracking of successful and failed requests, impacting auditing and troubleshooting capabilities.
  remediation: |
    Enable logging for read, write, and delete requests in the Azure Storage Table service through the Azure portal or using the Azure CLI.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/tables/table-storage-overview
  tags: cloud,devops,azure,microsoft,azure-storage,azure-cloud-config

flow: |
  code(1);
  for (let AccountData of iterate(template.accountList)) {
    AccountData = JSON.parse(AccountData);
    set("name", AccountData.Name);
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
      az storage logging show --services t --account-name "$name" --output json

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
          - 'name + " has logging for read, write, delete not enabled"'
# digest: 4a0a00473045022100d43341b6ed0d2768bc04ef8251e04b7f8d64a5bbe0f666146a2f6fd150fcf38a022007ba1b60438a19a01d8225a91d51b4814c6d758b1b56f68964875cc1b874fd36:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-table-logging-disabled-azure-storage-table-logging-not-enabled.yaml`](../../pocs/2025/2025_azure-storage-table-logging-disabled-azure-storage-table-logging-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-table-logging-disabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-logging-policies/ensure-storage-logging-is-enabled-for-table-service-for-read-requests
- https://www.binadox.com/blog/binadox-article-storage-table-service-logging/
- https://learn.microsoft.com/en-us/answers/questions/783468/how-to-enable-storage-account-logging-for-blobs-ta
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.1.0_L2.audit:c729d5bb65cb98fca9e1b8f918992b92
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/storage-table-service-logging.html
- https://learn.microsoft.com/en-us/azure/storage/common/manage-storage-analytics-logs
- https://docs.azure.cn/en-us/storage/common/storage-analytics-logging
- https://support.icompaas.com/support/solutions/articles/62000229868-ensure-storage-logging-is-enabled-for-table-service-for-read-write-and-delete-requests-
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v3.0.0_L2.audit:0c9911dc390522a6ae688670115aa6bc
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
