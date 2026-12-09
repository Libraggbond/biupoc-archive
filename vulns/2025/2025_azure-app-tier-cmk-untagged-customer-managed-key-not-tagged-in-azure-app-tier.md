---
title: 'azure-app-tier-cmk-untagged: Customer-Managed Key Not Tagged in Azure App Tier'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure App Tier
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-app-tier-cmk-untagged.yaml
biupoc_url: https://poc.biu.life/ti/v3ifSShC27yPz5_bcWsJVZDNLnT9N1yCQUPmh-UnGOHZKawPDDkSUZpjr7MEpwHFif1kJfv6sCWXX5fyu4ZDo2h8hIP7jutYu4DPadvLlzNmTQHllcDUIq1-bSG7
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-app-tier-cmk-untagged.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-app-tier-cmk-untagged: Customer-Managed Key Not Tagged in Azure App Tier

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v3ifSShC27yPz5_bcWsJVZDNLnT9N1yCQUPmh-UnGOHZKawPDDkSUZpjr7MEpwHFif1kJfv6sCWXX5fyu4ZDo2h8hIP7jutYu4DPadvLlzNmTQHllcDUIq1-bSG7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure App Tier
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that a Customer-Managed Key (CMK), also known as Bring Your Own Key (BYOK), is created and configured for your Microsoft Azure application tier to meet cloud security and compliance requirements. The conformity rule assumes all Azure cloud resources in your app tier are tagged with <app_tier_tag>:<app_tier_tag_value>. The tag set for your Azure application tier must be pre-configured in the Cloud Conformity console.

## PoC

```yaml
id: azure-app-tier-cmk-untagged
info:
  name: Customer-Managed Key Not Tagged in Azure App Tier
  author: princechaddha
  severity: high
  description: |
    Ensure that a Customer-Managed Key (CMK), also known as Bring Your Own Key (BYOK), is created and configured for your Microsoft Azure application tier to meet cloud security and compliance requirements. The conformity rule assumes all Azure cloud resources in your app tier are tagged with <app_tier_tag>:<app_tier_tag_value>. The tag set for your Azure application tier must be pre-configured in the Cloud Conformity console.
  impact: |
    Not using properly tagged CMKs may lead to non-compliance with security standards and make cloud resources difficult to manage and audit.
  remediation: |
    Ensure all Customer-Managed Keys used in the application tier are properly tagged according to organizational policies. Update the key's metadata through the Azure portal or Azure CLI.
  reference:
    - https://docs.microsoft.com/en-us/azure/key-vault/keys/about-keys-details
  tags: cloud,devops,azure,microsoft,keyvault,azure-cloud-config

flow: |
  code(1);
  for (let vaultName of iterate(template.vaultNames)) {
    set("vaultName", vaultName)
    code(2);
    for (let keyId of iterate(template.keyIds)) {
      set("keyId", keyId)
      code(3)
    }
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az keyvault list --query '[*].name' --output json

    extractors:
      - type: json
        name: vaultNames
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az keyvault key list --vault-name $vaultName --query '[?(attributes.enabled==`true`)].kid' --output json

    extractors:
      - type: json
        name: keyIds
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az keyvault key show --id $keyId --query 'tags' --output json

    matchers:
      - type: word
        words:
          - '{}'

    extractors:
      - type: dsl
        dsl:
          - 'vaultName + " CMK " + keyId + " is not properly tagged as part of the app-tier resource"'
# digest: 490a004630440220569cd95798e47c183ab44f75a846703ea0c3e9a6f9295809da50faa4bf400302022061aa5ba50dfd36eb233af955be3f2eb315207a2094c03cb7dac560acfd1a8c6b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-app-tier-cmk-untagged-customer-managed-key-not-tagged-in-azure-app-tier.yaml`](../../pocs/2025/2025_azure-app-tier-cmk-untagged-customer-managed-key-not-tagged-in-azure-app-tier.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-app-tier-cmk-untagged.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
