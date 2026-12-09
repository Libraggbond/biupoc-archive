---
title: 'azure-storage-encryption-missing: Azure Storage Infrastructure Encryption Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: azure-storage-encryption-missing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-encryption-missing.yaml
biupoc_url: https://poc.biu.life/ti/4celBJv3gg3XgKR0oMqz0AApy8x1bSThxz2RTuJQ72K15DFj4qIdfi3GPq6Eg3PJjM_VkgKPVQr6CQbUbiV4YPZr3DF3sIHmXJz94rk9iUxcQNc07Sj0wUycDNA
references:
- https://learn.microsoft.com/en-us/azure/storage/common/infrastructure-encryption-enable
- https://learn.microsoft.com/en-us/answers/questions/1572923/problems-with-infrastructure-encryption-(azure-sto
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-infrastructure-encryption-double-encryption-for-azure-storage/view
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v1.5.0_L2.audit:5cc10992249d08eea8e4464099ff62c9
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://guides.spectralops.io/docs/d9_azu_cry_49
- https://www.azadvertizer.net/azpolicyadvertizer/4733ea7b-a883-42fe-8cac-97454c2a9e4a.html
---

# azure-storage-encryption-missing: Azure Storage Infrastructure Encryption Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4celBJv3gg3XgKR0oMqz0AApy8x1bSThxz2RTuJQ72K15DFj4qIdfi3GPq6Eg3PJjM_VkgKPVQr6CQbUbiV4YPZr3DF3sIHmXJz94rk9iUxcQNc07Sj0wUycDNA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：azure-storage-encryption-missing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Infrastructure Encryption feature is enabled for your Azure Storage accounts in order to use encryption at the hardware level on top of the default software encryption provided by Microsoft Azure cloud.

## PoC

```yaml
id: azure-storage-encryption-missing
info:
  name: Azure Storage Infrastructure Encryption Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that Infrastructure Encryption feature is enabled for your Azure Storage accounts in order to use encryption at the hardware level on top of the default software encryption provided by Microsoft Azure cloud.
  impact: |
    Without Infrastructure Encryption, your data may be exposed to higher risks, as it lacks the additional hardware level security layer which complements the default software-based encryption.
  remediation: |
    Enable Infrastructure Encryption on your Azure Storage accounts to ensure data is encrypted at both software and hardware levels, enhancing the security posture.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-service-encryption
  tags: cloud,devops,azure,microsoft,azure-storage,azure-cloud-config

flow: |
  code(1);
  for (let StorageData of iterate(template.storageList)) {
    set("name", StorageData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az storage account list --query '[*].name'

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
      az storage account show --name "$name" --query '{"requireInfrastructureEncryption":encryption.requireInfrastructureEncryption}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"requireInfrastructureEncryption": null'

    extractors:
      - type: dsl
        dsl:
          - 'name + " does not have Infrastructure Encryption enabled"'
# digest: 4a0a00473045022058e83abcaee7c75c16e574bce46a0e0f3517d6c37faca718c588f621ff9d5af6022100a1cf12fcb22c57549b477b80a782d54d135c0e2c3ff40c91ed8a5c4ebc6bea65:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-encryption-missing-azure-storage-infrastructure-encryption-not-enabled.yaml`](../../pocs/2025/2025_azure-storage-encryption-missing-azure-storage-infrastructure-encryption-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-encryption-missing.yaml
- https://learn.microsoft.com/en-us/azure/storage/common/infrastructure-encryption-enable
- https://learn.microsoft.com/en-us/answers/questions/1572923/problems-with-infrastructure-encryption-(azure-sto
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-infrastructure-encryption-double-encryption-for-azure-storage/view
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v1.5.0_L2.audit:5cc10992249d08eea8e4464099ff62c9
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://guides.spectralops.io/docs/d9_azu_cry_49
- https://www.azadvertizer.net/azpolicyadvertizer/4733ea7b-a883-42fe-8cac-97454c2a9e4a.html
