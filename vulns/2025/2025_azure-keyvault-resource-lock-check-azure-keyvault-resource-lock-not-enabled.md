---
title: 'azure-keyvault-resource-lock-check: Azure KeyVault Resource Lock Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure KeyVault
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/locks/azure-keyvault-resource-lock-check.yaml
biupoc_url: https://poc.biu.life/ti/_2K69Onb87dJFadUJQcaKMOpLByExsjvyCh15V4tFOyR0wffYRJCs43kvl7eMqmAk-YU3epBcMBzNaxjcc1LwezssTXhy2cNStP50AzKzN2Cl2VIfM8hOO5w
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-resource-lock-check.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources
- https://github.com/Azure/bicep/discussions/10302
- https://dzone.com/articles/protect-azure-key-vault-resources
- https://notes.kodekloud.com/docs/Microsoft-Azure-Security-Technologies-AZ-500/Enterprise-Governance/Enable-resource-locks/page
---

# azure-keyvault-resource-lock-check: Azure KeyVault Resource Lock Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_2K69Onb87dJFadUJQcaKMOpLByExsjvyCh15V4tFOyR0wffYRJCs43kvl7eMqmAk-YU3epBcMBzNaxjcc1LwezssTXhy2cNStP50AzKzN2Cl2VIfM8hOO5w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure KeyVault
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all your mission critical Azure cloud resources have resource locks enabled so that certain users are not able to delete or modify these resources in order to help prevent accidental and malicious changes or deletion.

## PoC

```yaml
id: azure-keyvault-resource-lock-check
info:
  name: Azure KeyVault Resource Lock Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that all your mission critical Azure cloud resources have resource locks enabled so that certain users are not able to delete or modify these resources in order to help prevent accidental and malicious changes or deletion.
  impact: |
    Not having resource locks on mission-critical resources can lead to accidental or malicious modifications and deletions, potentially compromising the security and stability of the application.
  remediation: |
    Apply resource locks to all critical Azure resources, particularly Key Vaults. Use either the "ReadOnly" or "CanNotDelete" lock levels to prevent unwanted changes or deletions.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources
  tags: cloud,devops,azure,microsoft,keyvault,azure-cloud-config

flow: |
  code(1);
  for (let keyVaultData of iterate(template.keyvaultdata)) {
    keyVaultData = JSON.parse(keyVaultData)
    set("resource", keyVaultData.id)
    code(2)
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
        name: keyvaultdata
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az lock list --resource $resource --query '[*].{"name":name,"level":level}'

    matchers:
      - type: word
        words:
          - '"CanNotDelete"'
          - '"ReadOnly"'

      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'resource + " does not have the required resource lock level"'
# digest: 4a0a00473045022100e283010257f00f5f623adbc1fe48ad2a8909c0b63b44c45e1694ad5a5be1efae022052992cfe6a58f8ef77af0200220aede9ea52f544fcc1f372f7a5b1b6f51e19a8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-keyvault-resource-lock-check-azure-keyvault-resource-lock-not-enabled.yaml`](../../pocs/2025/2025_azure-keyvault-resource-lock-check-azure-keyvault-resource-lock-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/locks/azure-keyvault-resource-lock-check.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-resource-lock-check.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources
- https://github.com/Azure/bicep/discussions/10302
- https://dzone.com/articles/protect-azure-key-vault-resources
- https://notes.kodekloud.com/docs/Microsoft-Azure-Security-Technologies-AZ-500/Enterprise-Governance/Enable-resource-locks/page
