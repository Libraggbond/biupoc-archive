---
title: 'azure-sql-tde-cmk-not-used: Azure SQL TDE Protector Not Using BYOK'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure SQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-tde-cmk-not-used.yaml
biupoc_url: https://poc.biu.life/ti/cTwXoFo1LXcmJ4roAHXyPm6ew4y_57X3yEnMrqltT4sh157IfbhscuA4HEU452s4MVxmwRsxbB074t-ZddMzRCyA9MvBxPtaGo9pHwQTlO-a2JxYB8egxg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-tde-cmk-not-used.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-byok-overview
- https://www.azadvertizer.net/azpolicyadvertizer/0a370ff3-6cab-4e85-8995-295fd854c5b8.html
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-byok-configure
---

# azure-sql-tde-cmk-not-used: Azure SQL TDE Protector Not Using BYOK

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cTwXoFo1LXcmJ4roAHXyPm6ew4y_57X3yEnMrqltT4sh157IfbhscuA4HEU452s4MVxmwRsxbB074t-ZddMzRCyA9MvBxPtaGo9pHwQTlO-a2JxYB8egxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure SQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure SQL server's Transparent Data Encryption protector (i.e. TDE master key) is encrypted with BYOK (Bring Your Own Key), also known as Customer-Managed Key (CMK), in order to protect your SQL databases with a key from your own Azure key vault. Using service-managed keys instead of BYOK can reduce control over encryption keys and security compliance.

## PoC

```yaml
id: azure-sql-tde-cmk-not-used
info:
  name: Azure SQL TDE Protector Not Using BYOK
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure SQL server's Transparent Data Encryption protector (i.e. TDE master key) is encrypted with BYOK (Bring Your Own Key), also known as Customer-Managed Key (CMK), in order to protect your SQL databases with a key from your own Azure key vault. Using service-managed keys instead of BYOK can reduce control over encryption keys and security compliance.
  impact: |
    Not using BYOK for TDE can limit control over data encryption and potentially fail to meet compliance requirements that mandate encryption key management.
  remediation: |
    Configure the Transparent Data Encryption (TDE) feature of your Azure SQL server to use a Customer-Managed Key (CMK) from your own Azure Key Vault.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-byok-azure-sql-configure
  tags: cloud,devops,azure,microsoft,sql,azure-cloud-config

flow: |
  code(1);
  for (let ServerData of iterate(template.serverList)) {
    ServerData = JSON.parse(ServerData);
    set("id", ServerData.id);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az sql server list --query '[*].{"id":id}'

    extractors:
      - type: json
        name: serverList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az sql server tde-key show --ids "$id" --query 'serverKeyType'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"ServiceManaged"'

    extractors:
      - type: dsl
        dsl:
          - 'id + " is not using a Customer-Managed Key (CMK)"'
# digest: 490a004630440220628f9296d6de147072cc589c87907330b971c786b11d075298670042c915d7e9022024fb2b5b38ab3921a7ab63446a31ce02134339258c35287280d08480d247928c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-sql-tde-cmk-not-used-azure-sql-tde-protector-not-using-byok.yaml`](../../pocs/2025/2025_azure-sql-tde-cmk-not-used-azure-sql-tde-protector-not-using-byok.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-tde-cmk-not-used.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-byok-overview
- https://www.azadvertizer.net/azpolicyadvertizer/0a370ff3-6cab-4e85-8995-295fd854c5b8.html
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-byok-configure
