---
title: 'azure-keyvault-recoverability-unconfigured: Key Vault Recoverability Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Key Vault
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-recoverability-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/9vQeVhwvUvMrYyTjQ_Upvg778D7Z0Ph7FMh2jsg7ntIbIQ7oqMsOsw3cpZwD67vXXN7QvH3FJKvSbKXSrkna5Q77VheYctHpzH9Sga8Ly55eb-3eDJo
references:
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v3.0.0_L1.audit:8cd6a4478d39fadd7b78baca9c0e0381
- https://support.icompaas.com/support/solutions/articles/62000234054-ensure-the-key-vault-is-recoverable-automated-
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-the-key-vault-is-recoverable
- https://learn.microsoft.com/en-us/azure/key-vault/general/key-vault-recovery
- https://learn.microsoft.com/en-us/azure/key-vault/general/common-error-codes
- https://github.com/Azure/azure-cli/issues/12346
- https://learn.microsoft.com/en-ca/answers/questions/2181752/how-to-fix-securityinvalidazurekeyvaultrecoverylev
---

# azure-keyvault-recoverability-unconfigured: Key Vault Recoverability Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9vQeVhwvUvMrYyTjQ_Upvg778D7Z0Ph7FMh2jsg7ntIbIQ7oqMsOsw3cpZwD67vXXN7QvH3FJKvSbKXSrkna5Q77VheYctHpzH9Sga8Ly55eb-3eDJo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Key Vault
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that production Azure Key Vaults are recoverable to prevent permanent deletion/purging of encryption keys, secrets, and certificates stored within these vaults. To make your Azure Key Vault instances recoverable, you need to enable both "Soft Delete" and "Do Not Purge" features. "Soft Delete" ensures recoverability for 90 days post-deletion, whereas "Do Not Purge" prevents any purging of the vault and its contents.

## PoC

```yaml
id: azure-keyvault-recoverability-unconfigured
info:
  name: Key Vault Recoverability Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that production Azure Key Vaults are recoverable to prevent permanent deletion/purging of encryption keys, secrets, and certificates stored within these vaults. To make your Azure Key Vault instances recoverable, you need to enable both "Soft Delete" and "Do Not Purge" features. "Soft Delete" ensures recoverability for 90 days post-deletion, whereas "Do Not Purge" prevents any purging of the vault and its contents.
  impact: |
    Failure to configure recoverability settings can lead to irreversible loss of critical data stored in Azure Key Vaults due to permanent deletion.
  remediation: |
    Enable "Soft Delete" and "Do Not Purge" on all Azure Key Vaults to ensure they are recoverable and protected against permanent deletion.
  reference:
    - https://docs.microsoft.com/en-us/azure/key-vault/general/soft-delete-overview
  tags: cloud,devops,azure,microsoft,keyvault,azure-cloud-config

flow: |
  code(1);
  for (let VaultName of iterate(template.vaultNames)) {
    set("name", VaultName)
    code(2)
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
      az keyvault show --name $name --query 'properties.{"enableSoftDelete":enableSoftDelete,"enablePurgeProtection":enablePurgeProtection}' --output json

    matchers:
      - type: word
        words:
          - 'enablePurgeProtection": null'
          - 'enableSoftDelete": null'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'name + " is not configured for recoverability with both Soft Delete and Do Not Purge enabled"'
# digest: 4a0a0047304502201e5dff74fed01a29fd5740eddb132fc8216efab74f019ab6a87395787885386c022100ad324292574c0cd0cac7c41872517a5855c608ae76ddea1c57739c53b8794b9e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-keyvault-recoverability-unconfigured-key-vault-recoverability-not-configured.yaml`](../../pocs/2025/2025_azure-keyvault-recoverability-unconfigured-key-vault-recoverability-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-recoverability-unconfigured.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v3.0.0_L1.audit:8cd6a4478d39fadd7b78baca9c0e0381
- https://support.icompaas.com/support/solutions/articles/62000234054-ensure-the-key-vault-is-recoverable-automated-
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-the-key-vault-is-recoverable
- https://learn.microsoft.com/en-us/azure/key-vault/general/key-vault-recovery
- https://learn.microsoft.com/en-us/azure/key-vault/general/common-error-codes
- https://github.com/Azure/azure-cli/issues/12346
- https://learn.microsoft.com/en-ca/answers/questions/2181752/how-to-fix-securityinvalidazurekeyvaultrecoverylev
