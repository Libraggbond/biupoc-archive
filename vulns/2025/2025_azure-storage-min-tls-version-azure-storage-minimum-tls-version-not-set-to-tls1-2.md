---
title: 'azure-storage-min-tls-version: Azure Storage Minimum TLS Version Not Set to TLS1_2'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Storage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-min-tls-version.yaml
biupoc_url: https://poc.biu.life/ti/TsIZDAbxYRtXd4-2HW6L1CF2AbEY04vNHgDqU5DgAvtQd5qs_MeRkta2EuuBEutP7TptnjaJfpohwjyJYposVoZgSwr-swONiLojhyyJHzRetNXjdqKv4zbDMHvD
references:
- https://learn.microsoft.com/en-us/azure/storage/common/transport-layer-security-configure-minimum-version
- https://learn.microsoft.com/en-us/azure/storage/common/transport-layer-security-configure-migrate-to-tls2
- https://stackoverflow.com/questions/66481490/minimum-tls-version-in-azure-storage-account
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v3.0.0_L1.audit:aa357bb5ba0c99c46756f695989add07
- https://blog.tyang.org/2025/02/10/updated-azure-policy-for-storage-minimum-tls-ver
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://aquasecurity.github.io/tfsec/v1.20.0/checks/azure/storage/use-secure-tls-policy/
- https://www.azadvertizer.net/azpolicyadvertizer/fe83a0eb-a853-422d-aac2-1bffd182c5d0.html
- https://orca.security/resources/blog/azure-storage-account-is-not-using-tls-1-2-version/
- https://techcommunity.microsoft.com/blog/azurepaasblog/azure-storage---tls-1-0-and-1-1-retirement/4281140
---

# azure-storage-min-tls-version: Azure Storage Minimum TLS Version Not Set to TLS1_2

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TsIZDAbxYRtXd4-2HW6L1CF2AbEY04vNHgDqU5DgAvtQd5qs_MeRkta2EuuBEutP7TptnjaJfpohwjyJYposVoZgSwr-swONiLojhyyJHzRetNXjdqKv4zbDMHvD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Storage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all your Microsoft Azure Storage accounts are using the latest available version of the TLS protocol in order to enhance the security of the connection between your storage accounts and their clients/applications, and comply with the industry standards.

## PoC

```yaml
id: azure-storage-min-tls-version
info:
  name: Azure Storage Minimum TLS Version Not Set to TLS1_2
  author: princechaddha
  severity: medium
  description: |
    Ensure that all your Microsoft Azure Storage accounts are using the latest available version of the TLS protocol in order to enhance the security of the connection between your storage accounts and their clients/applications, and comply with the industry standards.
  impact: |
    Not using the latest version of the TLS protocol may expose data transfers to or from Azure Storage accounts to higher security risks.
  remediation: |
    Configure all Azure Storage accounts to use TLS version 1.2 as the minimum required version for connections to ensure compliance with industry standards and enhanced security.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-security-guide
  tags: cloud,devops,azure,microsoft,storage,azure-cloud-config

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
      az storage account show --name "$name" --query 'minimumTlsVersion'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'TLS'

      - type: word
        words:
          - 'TLS1_2'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'name + " is not using TLS version 1.2"'
# digest: 4a0a00473045022100e9023322e9ee80afad2c173008e3e0e15779f010125a9f47f77190f825278775022047ea42208779c19cb6b3d583dd579117369def5df4c2aa43949387c70a85f884:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-min-tls-version-azure-storage-minimum-tls-version-not-set-to-tls1-2.yaml`](../../pocs/2025/2025_azure-storage-min-tls-version-azure-storage-minimum-tls-version-not-set-to-tls1-2.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-min-tls-version.yaml
- https://learn.microsoft.com/en-us/azure/storage/common/transport-layer-security-configure-minimum-version
- https://learn.microsoft.com/en-us/azure/storage/common/transport-layer-security-configure-migrate-to-tls2
- https://stackoverflow.com/questions/66481490/minimum-tls-version-in-azure-storage-account
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v3.0.0_L1.audit:aa357bb5ba0c99c46756f695989add07
- https://blog.tyang.org/2025/02/10/updated-azure-policy-for-storage-minimum-tls-ver
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://aquasecurity.github.io/tfsec/v1.20.0/checks/azure/storage/use-secure-tls-policy/
- https://www.azadvertizer.net/azpolicyadvertizer/fe83a0eb-a853-422d-aac2-1bffd182c5d0.html
- https://orca.security/resources/blog/azure-storage-account-is-not-using-tls-1-2-version/
- https://techcommunity.microsoft.com/blog/azurepaasblog/azure-storage---tls-1-0-and-1-1-retirement/4281140
