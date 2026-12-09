---
title: 'azure-sql-mi-tde-cmk-not-enabled: Azure SQL MI TDE Not Using Customer-Managed Keys'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure SQL MI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-mi-tde-cmk-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/qjPRcz9xXgq92b3Wx7sqP1xYv9dH3QKLKUsi8y1in-ikCh_6VKIFGfQeeQ2Kl0e8EVGEFK1enTssde7cl9ZOCgIhsEMNpTJpt4RlS7OKHve2dJUpmJYNM8sq6Ee7K7H98yF8JgYzkBQ
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Sql/azure-sql-mi-tde-cmk.html
- https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/troubleshoot-tde?view=azuresqldb-current
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-byok-overview?view=azuresql
- https://www.linkedin.com/posts/chiranjeevi-vamsy_how-to-make-use-of-cmk-tde-instead-of-smk-activity-7108719448923987968-5Q2N
- https://learn.microsoft.com/en-us/answers/questions/1274684/sql-mi-encryption-is-not-automatic
- https://www.sqlshack.com/tde-customer-managed-keys-in-azure-sql-database/
- https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/mssql_managed_instance_transparent_data_encryption
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.youtube.com/watch?v=deZuQd59Ud8
- https://medium.com/@ahmet.arsan/sql-managed-instance-with-customer-managed-tde-keys-8506966ac87d
---

# azure-sql-mi-tde-cmk-not-enabled: Azure SQL MI TDE Not Using Customer-Managed Keys

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qjPRcz9xXgq92b3Wx7sqP1xYv9dH3QKLKUsi8y1in-ikCh_6VKIFGfQeeQ2Kl0e8EVGEFK1enTssde7cl9ZOCgIhsEMNpTJpt4RlS7OKHve2dJUpmJYNM8sq6Ee7K7H98yF8JgYzkBQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure SQL MI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Transparent Data Encryption (TDE) with Customer-Managed Keys (CMKs) is enabled for your Microsoft Azure SQL managed instances. The TDE protector configured for your Azure SQL managed instances must be encrypted with a Customer-Managed Key in order to protect your managed SQL databases with a key from your own Azure key vault. This enables you to have full control over the encryption and decryption process and meet strict compliance requirements.

## PoC

```yaml
id: azure-sql-mi-tde-cmk-not-enabled
info:
  name: Azure SQL MI TDE Not Using Customer-Managed Keys
  author: princechaddha
  severity: medium
  description: |
    Ensure that Transparent Data Encryption (TDE) with Customer-Managed Keys (CMKs) is enabled for your Microsoft Azure SQL managed instances. The TDE protector configured for your Azure SQL managed instances must be encrypted with a Customer-Managed Key in order to protect your managed SQL databases with a key from your own Azure key vault. This enables you to have full control over the encryption and decryption process and meet strict compliance requirements.
  impact: |
    Not using Customer-Managed Keys for Transparent Data Encryption can compromise data security by relying on less controlled service-managed keys and potentially fail to meet compliance requirements.
  remediation: |
    Configure Transparent Data Encryption to use Customer-Managed Keys by setting the TDE protector to use a key from your Azure key vault for your SQL managed instances.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-tde-overview
  tags: cloud,devops,azure,microsoft,sql-managed-instance,azure-cloud-config

flow: |
  code(1);
  for (let SQLMI of iterate(template.sqlManagedInstanceList)) {
    set("ids", SQLMI);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az sql mi list --query '[*].{"id":id}'

    extractors:
      - type: json
        name: sqlManagedInstanceList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az sql mi tde-key show --ids "$ids" --query 'serverKeyType'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"ServiceManaged"'

    extractors:
      - type: dsl
        dsl:
          - 'ids + " is using a service-managed key for TDE, not a CMK"'
# digest: 490a00463044022038d91d0a95fa1355a1c032c403dae82aad4c38de8f7949e96be2840be0b479f202206988d3179e518607544a93433cd0606580437539ca57593318edb506b505cc0c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-sql-mi-tde-cmk-not-enabled-azure-sql-mi-tde-not-using-customer-managed-keys.yaml`](../../pocs/2025/2025_azure-sql-mi-tde-cmk-not-enabled-azure-sql-mi-tde-not-using-customer-managed-keys.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-mi-tde-cmk-not-enabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Sql/azure-sql-mi-tde-cmk.html
- https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/troubleshoot-tde?view=azuresqldb-current
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-byok-overview?view=azuresql
- https://www.linkedin.com/posts/chiranjeevi-vamsy_how-to-make-use-of-cmk-tde-instead-of-smk-activity-7108719448923987968-5Q2N
- https://learn.microsoft.com/en-us/answers/questions/1274684/sql-mi-encryption-is-not-automatic
- https://www.sqlshack.com/tde-customer-managed-keys-in-azure-sql-database/
- https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/mssql_managed_instance_transparent_data_encryption
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.youtube.com/watch?v=deZuQd59Ud8
- https://medium.com/@ahmet.arsan/sql-managed-instance-with-customer-managed-tde-keys-8506966ac87d
