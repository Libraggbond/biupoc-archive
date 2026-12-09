---
title: 'azure-storage-trusted-access-disabled: Azure Storage Trusted Microsoft Services Access Disabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Storage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-trusted-access-disabled.yaml
biupoc_url: https://poc.biu.life/ti/hvygOQjxEAsWFuGA_2fK3gOTDc8r9oCtqr5rTOzLxcVvrpn2_ectFEsc0OvWaI-J0CR5CDYvwKGjMQJm8Uaom081NC8oqDJF7ScDE9vSG9Yk0nu_UsCAIOKOIe3RKM1lKZYHhg
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/enable-trusted-microsoft-services-for-storage-account-access
- https://learn.microsoft.com/en-us/azure/search/search-indexer-howto-access-trusted-service-exception
- https://learn.microsoft.com/en-us/answers/questions/1886053/storage-account-)-network-when-public-access-is-di
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/enable-trusted-microsoft-services.html
- https://stackoverflow.com/questions/78521184/accessing-azure-storage-accounts-after-disabling-the-public-access
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L2_v1.3.1.audit:1d5f821001c554e299188a3b765bbf49
- https://docs.datadoghq.com/security/default_rules/mpx-tee-gng/
- https://learn.microsoft.com/en-us/azure/storage/common/policy-reference
- https://www.azadvertizer.net/azpolicyadvertizer/4f031cbb-b5f0-41ae-ab85-ca972ae1e3de.html
- https://docs.azure.cn/en-us/storage/common/storage-network-security-limitations
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-storage-trusted-access-disabled: Azure Storage Trusted Microsoft Services Access Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hvygOQjxEAsWFuGA_2fK3gOTDc8r9oCtqr5rTOzLxcVvrpn2_ectFEsc0OvWaI-J0CR5CDYvwKGjMQJm8Uaom081NC8oqDJF7ScDE9vSG9Yk0nu_UsCAIOKOIe3RKM1lKZYHhg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Storage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "Allow trusted Microsoft services to access this storage account" exception is enabled within your Azure Storage account configuration settings to grant access to trusted cloud services.

## PoC

```yaml
id: azure-storage-trusted-access-disabled
info:
  name: Azure Storage Trusted Microsoft Services Access Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that "Allow trusted Microsoft services to access this storage account" exception is enabled within your Azure Storage account configuration settings to grant access to trusted cloud services.
  impact: |
    Not allowing trusted Microsoft services to access the storage account can restrict functionality and impact service continuity.
  remediation: |
    Enable the "Allow trusted Microsoft services to access this storage account" exception in the Azure portal under Storage account settings.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-network-security
  tags: cloud,devops,azure,microsoft,storage,azure-cloud-config

flow: |
  code(1);
  for (let StorageAccountData of iterate(template.storageAccounts)) {
    StorageAccountData = JSON.parse(StorageAccountData);
    set("name", StorageAccountData.Name);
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
      az storage account show --name "$name" --query 'networkRuleSet.bypass' --output json

    matchers:
      - type: word
        words:
          - 'None'

    extractors:
      - type: dsl
        dsl:
          - 'name + " does not have trusted Microsoft services access enabled"'
# digest: 4a0a00473045022002c7fbf359dd81142d5676a3b57655b4534ed89bf26361f27d81076142510edb022100fa8914e52bb9f82365def85aef6e854da9bdfc7a707baa0da7ffd79a0bf37690:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-trusted-access-disabled-azure-storage-trusted-microsoft-services-access-disa.yaml`](../../pocs/2025/2025_azure-storage-trusted-access-disabled-azure-storage-trusted-microsoft-services-access-disa.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-trusted-access-disabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/enable-trusted-microsoft-services-for-storage-account-access
- https://learn.microsoft.com/en-us/azure/search/search-indexer-howto-access-trusted-service-exception
- https://learn.microsoft.com/en-us/answers/questions/1886053/storage-account-)-network-when-public-access-is-di
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/enable-trusted-microsoft-services.html
- https://stackoverflow.com/questions/78521184/accessing-azure-storage-accounts-after-disabling-the-public-access
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L2_v1.3.1.audit:1d5f821001c554e299188a3b765bbf49
- https://docs.datadoghq.com/security/default_rules/mpx-tee-gng/
- https://learn.microsoft.com/en-us/azure/storage/common/policy-reference
- https://www.azadvertizer.net/azpolicyadvertizer/4f031cbb-b5f0-41ae-ab85-ca972ae1e3de.html
- https://docs.azure.cn/en-us/storage/common/storage-network-security-limitations
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
