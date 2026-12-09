---
title: 'azure-database-tier-cmk-absent: Customer-Managed Key Not Configured for Azure Database Tier'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Database Tier
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-database-tier-cmk-absent.yaml
biupoc_url: https://poc.biu.life/ti/MAheqZVJf8fiHjFWt0-O0MPrAUzLWSz7pPgp4BvIMZv_cHKSiT57uKvfiIcVCSSl2AQzZ9xdz8gmFd3w57jP6xeJbsIz-CCsznFIZKMuoqa6HH3utFnp5WT2BEnc8N5e2GZ2FQRrTN_S
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-database-tier-cmk-absent.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/troubleshoot-tde?view=azuresqldb-current
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-byok-overview?view=azuresql
- https://www.binadox.com/blog/binadox-article-database-tier-customer-master-key/
---

# azure-database-tier-cmk-absent: Customer-Managed Key Not Configured for Azure Database Tier

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MAheqZVJf8fiHjFWt0-O0MPrAUzLWSz7pPgp4BvIMZv_cHKSiT57uKvfiIcVCSSl2AQzZ9xdz8gmFd3w57jP6xeJbsIz-CCsznFIZKMuoqa6HH3utFnp5WT2BEnc8N5e2GZ2FQRrTN_S) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Database Tier
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that a Customer-Managed Key (CMK), also known as Bring Your Own Key (BYOK), is created and configured for your Microsoft Azure database tier to meet cloud security and compliance requirements within your organization. This check verifies if Azure database resources tagged with specific values use a CMK.

## PoC

```yaml
id: azure-database-tier-cmk-absent
info:
  name: Customer-Managed Key Not Configured for Azure Database Tier
  author: princechaddha
  severity: high
  description: |
    Ensure that a Customer-Managed Key (CMK), also known as Bring Your Own Key (BYOK), is created and configured for your Microsoft Azure database tier to meet cloud security and compliance requirements within your organization. This check verifies if Azure database resources tagged with specific values use a CMK.
  impact: |
    Not using a Customer-Managed Key for your database tier can lead to non-compliance with security standards and regulations, potentially increasing security risks.
  remediation: |
    Configure a Customer-Managed Key for your Azure database tier by setting the appropriate policies through Azure portal or using Azure CLI.
  reference:
    - https://docs.microsoft.com/en-us/azure/key-vault/keys/about-keys
  tags: cloud,devops,azure,microsoft,azure-key-vault,azure-cloud-config

flow: |
  code(1);
  for (let vaultName of iterate(template.vaultNames)) {
    set("vaultName", vaultName);
    code(2);
    for (let keyId of iterate(template.keyIds)) {
      set("keyId", keyId);
      code(3);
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
          - 'vaultName + " key " + keyId + " does not have required database-tier tags"'
# digest: 4a0a00473045022062891d81a2a23965f104832c126d959bfd643dd788dfa07e0c4d2e1a9a28102602210083a572774728728179488ce7e1650a3aa0d1b28db3c8b215cdb9961058ec17af:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-database-tier-cmk-absent-customer-managed-key-not-configured-for-azure-database-tier.yaml`](../../pocs/2025/2025_azure-database-tier-cmk-absent-customer-managed-key-not-configured-for-azure-database-tier.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-database-tier-cmk-absent.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/troubleshoot-tde?view=azuresqldb-current
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-byok-overview?view=azuresql
- https://www.binadox.com/blog/binadox-article-database-tier-customer-master-key/
