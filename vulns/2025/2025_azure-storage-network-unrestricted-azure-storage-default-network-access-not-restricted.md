---
title: 'azure-storage-network-unrestricted: Azure Storage Default Network Access Not Restricted'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure-storage-network-unrestricted
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-network-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/ldjsHF3Cl13bM-phrILdS_XEOQPUrOWybf2EAhpHUt_fSeDULU_C25NFt7ch1B0rCeewEHnKy7qs7D_JZ1yMQzFL4eYbzeyfA1Cl38rdUKyinquRU9N0y6k2-6HUyg
references:
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/storage/common/storage-network-security-set-default-access
- https://learn.microsoft.com/en-us/azure/storage/common/storage-network-security
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/restrict-default-network-access.html
- https://www.azadvertizer.net/azpolicyadvertizer/34c877ad-507e-4c82-993e-3452a6e0ad3c.html
- https://learn.microsoft.com/en-us/answers/questions/611569/azure-storage-account-network-restrictions
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/set-default-network-access-rule-for-storage-accounts-to-deny
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L1.audit:9cb3063f93040119f1ed20fcfb8147ce
---

# azure-storage-network-unrestricted: Azure Storage Default Network Access Not Restricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ldjsHF3Cl13bM-phrILdS_XEOQPUrOWybf2EAhpHUt_fSeDULU_C25NFt7ch1B0rCeewEHnKy7qs7D_JZ1yMQzFL4eYbzeyfA1Cl38rdUKyinquRU9N0y6k2-6HUyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure-storage-network-unrestricted
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure Storage account is configured to deny access to traffic from all networks (including Internet traffic). By restricting access to your storage account default network, you add a new layer of security, since the default action is to accept connections from clients on any network. To limit access to selected networks or IP addresses, you must first change the default action from "Allow" to "Deny".

## PoC

```yaml
id: azure-storage-network-unrestricted
info:
  name: Azure Storage Default Network Access Not Restricted
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure Storage account is configured to deny access to traffic from all networks (including Internet traffic). By restricting access to your storage account default network, you add a new layer of security, since the default action is to accept connections from clients on any network. To limit access to selected networks or IP addresses, you must first change the default action from "Allow" to "Deny".
  impact: |
    If the default network access is set to "Allow", all networks, including the Internet, can access the selected Azure Storage account, potentially exposing sensitive data or resources.
  remediation: |
    Configure the network access rule for Azure Storage accounts to "Deny" to restrict access to selected networks only, enhancing security by preventing unwanted or unauthorized access.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-network-security
  tags: cloud,devops,azure,microsoft,storage,azure-cloud-config

flow: |
  code(1);
  for (let StorageData of iterate(template.storageList)) {
    StorageData = JSON.parse(StorageData);
    set("name", StorageData.Name);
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
        name: storageList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az storage account show --name "$name" --query 'networkRuleSet.defaultAction'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"Allow"'

    extractors:
      - type: dsl
        dsl:
          - 'name + " storage account network access is not restricted (default action is Allow)"'
# digest: 4b0a00483046022100b134f23d6bca83db24238938a52cf18e2eb04755dfeb074a0182bee3302865db022100d0ee226dccb49f7d57133c1867ff243e2395f2b0a12281330b3d0591184363ab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-network-unrestricted-azure-storage-default-network-access-not-restricted.yaml`](../../pocs/2025/2025_azure-storage-network-unrestricted-azure-storage-default-network-access-not-restricted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-network-unrestricted.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/storage/common/storage-network-security-set-default-access
- https://learn.microsoft.com/en-us/azure/storage/common/storage-network-security
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/restrict-default-network-access.html
- https://www.azadvertizer.net/azpolicyadvertizer/34c877ad-507e-4c82-993e-3452a6e0ad3c.html
- https://learn.microsoft.com/en-us/answers/questions/611569/azure-storage-account-network-restrictions
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/set-default-network-access-rule-for-storage-accounts-to-deny
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L1.audit:9cb3063f93040119f1ed20fcfb8147ce
