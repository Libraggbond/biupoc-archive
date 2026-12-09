---
title: 'azure-storage-cross-tenant-replication-disabled: Azure Storage Cross-Tenant Replication Disabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Storage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-cross-tenant-replication-disabled.yaml
biupoc_url: https://poc.biu.life/ti/WJN5WaTkmmNQx3e6w7uRur3HukRFx6t3IL8HKjMz8Yz6yv5mKpt3pJSEQcICiH9cLzrAVlXTRh0rDpocA-7oUooDo2qFcvDWNYvj5H6w1OQ2IoZaS_NPXInNqy34R4o
references:
- https://learn.microsoft.com/en-us/azure/storage/blobs/object-replication-prevent-cross-tenant-policies
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/disable-cross-tenant-replication.html
- https://learn.microsoft.com/en-us/answers/questions/1368638/what-will-be-the-impact-by-disabling-cross-tenant
- https://docs.datadoghq.com/security/default_rules/def-000-etc/
- https://www.azadvertizer.net/azpolicyadvertizer/92a89a79-6c52-4a7e-a03f-61306fc49312.html
- https://hub.guardrails.turbot.com/mods/azure/policies/azure-storage/storageAccountCrossTenantReplication
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.1.0_L1.audit:d2e68a3f2d8e1da43094e4d4449c2c23
- https://hub.prowler.com/check/storage_cross_tenant_replication_disabled
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-storage-account-cross-tenant-replication/
---

# azure-storage-cross-tenant-replication-disabled: Azure Storage Cross-Tenant Replication Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WJN5WaTkmmNQx3e6w7uRur3HukRFx6t3IL8HKjMz8Yz6yv5mKpt3pJSEQcICiH9cLzrAVlXTRh0rDpocA-7oUooDo2qFcvDWNYvj5H6w1OQ2IoZaS_NPXInNqy34R4o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Storage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Cross-Tenant Replication feature is disabled for your Azure Storage accounts in order to prevent object replication across Microsoft Entra tenants. Cross-Tenant Replication enables replication of data across different Microsoft Entra tenants, allowing for redundancy and disaster recovery across organizational boundaries. Although advantageous for data accessibility and sharing, this feature also poses a significant security risk if not properly managed. Potential risks include unauthorized data access, data leakage, and compliance breaches.

## PoC

```yaml
id: azure-storage-cross-tenant-replication-disabled
info:
  name: Azure Storage Cross-Tenant Replication Disabled
  author: princechaddha
  severity: high
  description: |
    Ensure that the Cross-Tenant Replication feature is disabled for your Azure Storage accounts in order to prevent object replication across Microsoft Entra tenants. Cross-Tenant Replication enables replication of data across different Microsoft Entra tenants, allowing for redundancy and disaster recovery across organizational boundaries. Although advantageous for data accessibility and sharing, this feature also poses a significant security risk if not properly managed. Potential risks include unauthorized data access, data leakage, and compliance breaches.
  impact: |
    Enabled Cross-Tenant Replication can lead to unauthorized data access and data leakage, posing significant security and compliance risks.
  remediation: |
    Disable the Cross-Tenant Replication feature for Azure Storage accounts to ensure data is not replicated across different Microsoft Entra tenants without authorization.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-redundancy
  tags: cloud,devops,azure,microsoft,storage,azure-cloud-config

flow: |
  code(1);
  for (let StorageAccount of iterate(template.storageAccountList)) {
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
        name: storageAccountList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az storage account show --name "$name" --query 'allowCrossTenantReplication'

    matchers:
      - type: word
        words:
          - 'true'

    extractors:
      - type: dsl
        dsl:
          - '"Cross-Tenant Replication is enabled for " + name + ", posing a security risk"'
# digest: 4b0a00483046022100ef0f1360870fe2845c40b84a1de7171a6612e371a0176675ced7d4fda7a1c4b5022100815143249c65ce85f872d8dd949c933cbb762d39fcf3e6bde403920f9c5aee75:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-cross-tenant-replication-disabled-azure-storage-cross-tenant-replication-dis.yaml`](../../pocs/2025/2025_azure-storage-cross-tenant-replication-disabled-azure-storage-cross-tenant-replication-dis.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-cross-tenant-replication-disabled.yaml
- https://learn.microsoft.com/en-us/azure/storage/blobs/object-replication-prevent-cross-tenant-policies
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/disable-cross-tenant-replication.html
- https://learn.microsoft.com/en-us/answers/questions/1368638/what-will-be-the-impact-by-disabling-cross-tenant
- https://docs.datadoghq.com/security/default_rules/def-000-etc/
- https://www.azadvertizer.net/azpolicyadvertizer/92a89a79-6c52-4a7e-a03f-61306fc49312.html
- https://hub.guardrails.turbot.com/mods/azure/policies/azure-storage/storageAccountCrossTenantReplication
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.1.0_L1.audit:d2e68a3f2d8e1da43094e4d4449c2c23
- https://hub.prowler.com/check/storage_cross_tenant_replication_disabled
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-storage-account-cross-tenant-replication/
