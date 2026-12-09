---
title: 'azure-keyvault-audit-not-enabled: Enable AuditEvent Logging for Azure Key Vaults'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Key Vaults
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-audit-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/udOlM3kUlrFghBk_1ebrV9pb1hKiSpWatnEjfYvuw2dJCYORe74ZX7g-ETqNaFxnknmRb7DAWgdy5vYJp_jjSVyuWVnF38C00IwOZZaxf-Ha70WhAor_7Y-aclNLlA
references:
- https://learn.microsoft.com/en-us/azure/key-vault/general/howto-logging
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/KeyVault/enable-audit-event-logging-for-azure-key-vaults.html
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v1.5.0_L1.audit:c3a3f847ca3bb43a9b3c11fa2abe4278
- https://learn.microsoft.com/en-us/azure/key-vault/general/logging
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-key-vault-logging-enabled/
- https://support.icompaas.com/support/solutions/articles/62000229907-ensure-that-logging-for-azure-key-vault-is-enabled-
- https://www.azadvertizer.net/azpolicyadvertizer/cf820ca0-f99e-4f3e-84fb-66e913812d21.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://samilamppu.com/2023/05/12/auditing-azure-key-vault-activities/
- https://zimmergren.net/azure-key-vault-diagnostics-who-accessing-your-vault/
---

# azure-keyvault-audit-not-enabled: Enable AuditEvent Logging for Azure Key Vaults

> 数据来源：[BiuPoC](https://poc.biu.life/ti/udOlM3kUlrFghBk_1ebrV9pb1hKiSpWatnEjfYvuw2dJCYORe74ZX7g-ETqNaFxnknmRb7DAWgdy5vYJp_jjSVyuWVnF38C00IwOZZaxf-Ha70WhAor_7Y-aclNLlA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Key Vaults
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that AuditEvent logging is enabled for all Azure Key Vault instances in order to record any interactions with your vaults for enhancing data protection and compliance within your Azure cloud account. With Azure Key Vault, you can safeguard encryption keys and application secrets like passwords using keys stored in Hardware Security Modules (HSMs).

## PoC

```yaml
id: azure-keyvault-audit-not-enabled
info:
  name: Enable AuditEvent Logging for Azure Key Vaults
  author: princechaddha
  severity: medium
  description: |
    Ensure that AuditEvent logging is enabled for all Azure Key Vault instances in order to record any interactions with your vaults for enhancing data protection and compliance within your Azure cloud account. With Azure Key Vault, you can safeguard encryption keys and application secrets like passwords using keys stored in Hardware Security Modules (HSMs).
  impact: |
    Lack of AuditEvent logging can hinder incident detection and increase the risk of unauthorized access without traceability.
  remediation: |
    Enable the AuditEvent logging for Azure Key Vaults to ensure all access and operations are logged, enhancing security and compliance.
  reference:
    - https://docs.microsoft.com/en-us/azure/key-vault/general/overview-security
  tags: cloud,devops,azure,microsoft,keyvault,azure-cloud-config

flow: |
  code(1);
  for (let VaultData of iterate(template.vaultNames)) {
    set("vaultName", VaultData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az keyvault list --query '[*].id' --output json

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
      az monitor diagnostic-settings list --resource $vaultName --query '[*].logs | []' --output json

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'vaultName + " does not have AuditEvent logging enabled"'
# digest: 4b0a004830460221009ecb30a2408bfae3b16546bb9708027fc19de0320e4f57a838196cf5ec402e99022100d9b74974d2cd79d4af69c36db8f9b6e8990860c09f4a249ee337ced5e7c1696c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-keyvault-audit-not-enabled-enable-auditevent-logging-for-azure-key-vaults.yaml`](../../pocs/2025/2025_azure-keyvault-audit-not-enabled-enable-auditevent-logging-for-azure-key-vaults.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-audit-not-enabled.yaml
- https://learn.microsoft.com/en-us/azure/key-vault/general/howto-logging
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/KeyVault/enable-audit-event-logging-for-azure-key-vaults.html
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v1.5.0_L1.audit:c3a3f847ca3bb43a9b3c11fa2abe4278
- https://learn.microsoft.com/en-us/azure/key-vault/general/logging
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-key-vault-logging-enabled/
- https://support.icompaas.com/support/solutions/articles/62000229907-ensure-that-logging-for-azure-key-vault-is-enabled-
- https://www.azadvertizer.net/azpolicyadvertizer/cf820ca0-f99e-4f3e-84fb-66e913812d21.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://samilamppu.com/2023/05/12/auditing-azure-key-vault-activities/
- https://zimmergren.net/azure-key-vault-diagnostics-who-accessing-your-vault/
