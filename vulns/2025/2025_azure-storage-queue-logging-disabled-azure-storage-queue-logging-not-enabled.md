---
title: 'azure-storage-queue-logging-disabled: Azure Storage Queue Logging Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Storage Queue
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-queue-logging-disabled.yaml
biupoc_url: https://poc.biu.life/ti/Zo6F6yq00PTOow8wm2JCNgr_CLp0cfVS-d2DUPlrKBa1ncnQajbJO9VmuR87EuZPu1qR00Dzt6ObdJJrbyqZK5EXTlDmPOCuDJX1mHKZXuB3s27pQaQ
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-logging-policies/enable-requests-on-storage-logging-for-queue-service
- https://learn.microsoft.com/en-us/answers/questions/783468/how-to-enable-storage-account-logging-for-blobs-ta
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/azure/storage/queue-services-logging-enabled/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L2_v1.3.1.audit:eb7b1602f9599485749462cba65900b8
- https://avd.aquasec.com/misconfig/azure/storage-accounts/storage-account-queue-service-logging-enabled/
- https://support.icompaas.com/support/solutions/articles/62000234867-ensure-storage-logging-is-enabled-for-queue-service-for-read-write-and-delete-requests
- https://learn.microsoft.com/en-us/azure/storage/common/manage-storage-analytics-logs
- https://learn.microsoft.com/en-us/azure/storage/queues/monitor-queue-storage
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-storage-queue-logging-disabled: Azure Storage Queue Logging Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Zo6F6yq00PTOow8wm2JCNgr_CLp0cfVS-d2DUPlrKBa1ncnQajbJO9VmuR87EuZPu1qR00Dzt6ObdJJrbyqZK5EXTlDmPOCuDJX1mHKZXuB3s27pQaQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Storage Queue
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure Storage Queue service logging is enabled for read, write, and delete requests. The Storage Queue service records details of both successful and failed requests, including end-to-end latency, server latency, and authentication information, which is crucial for security and compliance.

## PoC

```yaml
id: azure-storage-queue-logging-disabled
info:
  name: Azure Storage Queue Logging Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure Storage Queue service logging is enabled for read, write, and delete requests. The Storage Queue service records details of both successful and failed requests, including end-to-end latency, server latency, and authentication information, which is crucial for security and compliance.
  impact: |
    Not enabling logging for Azure Storage Queue can result in insufficient data for auditing and lack of visibility into access patterns, potentially leading to unauthorized access and data breaches.
  remediation: |
    Enable logging for read, write, and delete requests in Azure Storage Queue service to ensure compliance and improve security monitoring.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/queues/storage-queues-introduction
  tags: cloud,devops,azure,microsoft,storage-queue,azure-cloud-config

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
      az storage logging show --services q --account-name "$name" --output json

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
          - 'name + " does not have logging enabled for delete, read, or write actions."'
# digest: 4a0a0047304502202d8d3c62b45b247ed11871f2345f33e073717dfee1c5b3e4d2fdb6d6a4d49c7d022100aa6fb9ae42fd21b1c5a33bc26761632a1b1a036534ab24aabe667d57b91f3875:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-queue-logging-disabled-azure-storage-queue-logging-not-enabled.yaml`](../../pocs/2025/2025_azure-storage-queue-logging-disabled-azure-storage-queue-logging-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-queue-logging-disabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-logging-policies/enable-requests-on-storage-logging-for-queue-service
- https://learn.microsoft.com/en-us/answers/questions/783468/how-to-enable-storage-account-logging-for-blobs-ta
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/azure/storage/queue-services-logging-enabled/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L2_v1.3.1.audit:eb7b1602f9599485749462cba65900b8
- https://avd.aquasec.com/misconfig/azure/storage-accounts/storage-account-queue-service-logging-enabled/
- https://support.icompaas.com/support/solutions/articles/62000234867-ensure-storage-logging-is-enabled-for-queue-service-for-read-write-and-delete-requests
- https://learn.microsoft.com/en-us/azure/storage/common/manage-storage-analytics-logs
- https://learn.microsoft.com/en-us/azure/storage/queues/monitor-queue-storage
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
