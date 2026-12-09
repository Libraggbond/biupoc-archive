---
title: 'azure-postgres-double-encryption-disabled: Azure PostgreSQL Single Server Double Encryption Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: Azure Postgres
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-double-encryption-disabled.yaml
biupoc_url: https://poc.biu.life/ti/cKiqHJIIP7x_FeJj5DGgok9tKK9iswpJbRmjizp8_kYywsg0T3EH1RYgmTaUgvWIvPNItR5X_R3GEBrYWTde7NlIpEumC2Zj25S7llb3k0OUEZBjVa8QPnyVVZnowclB5k0d4LV_uwiP
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/azure/azure-postgres-double-encryption-disabled.yaml
- https://learn.microsoft.com/en-us/azure/postgresql/security/security-configure-data-encryption
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/postgresql-double-encryption.html
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L1.audit:9158fc7c7d68de4720987febf24f86f5
- https://support.icompaas.com/support/solutions/articles/62000234799-enable-infrastructure-double-encryption-on-azure-postgresql-single-server-for-enhanced-data-protectio
- https://www.azadvertizer.net/azpolicyadvertizer/24fba194-95d6-48c0-aea7-f65bf859c598.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-postgres-double-encryption-disabled: Azure PostgreSQL Single Server Double Encryption Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cKiqHJIIP7x_FeJj5DGgok9tKK9iswpJbRmjizp8_kYywsg0T3EH1RYgmTaUgvWIvPNItR5X_R3GEBrYWTde7NlIpEumC2Zj25S7llb3k0OUEZBjVa8QPnyVVZnowclB5k0d4LV_uwiP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Postgres
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that infrastructure double encryption is enabled for your Single Server Azure PostgreSQL database servers in order to add a second layer of encryption for your PostgreSQL databases using a different encryption algorithm which provides enhanced data protection.

## PoC

```yaml
id: azure-postgres-double-encryption-disabled
info:
  name: Azure PostgreSQL Single Server Double Encryption Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that infrastructure double encryption is enabled for your Single Server Azure PostgreSQL database servers in order to add a second layer of encryption for your PostgreSQL databases using a different encryption algorithm which provides enhanced data protection.
  impact: |
    Lack of double encryption can lead to inadequate data protection and increased risk of data breach or unauthorized access.
  remediation: |
    Enable infrastructure double encryption on all your Azure PostgreSQL Single Server databases to ensure an additional layer of security.
  reference:
    - https://docs.microsoft.com/en-us/azure/postgresql/concepts-data-security-encryption
  tags: cloud,devops,azure,microsoft,postgresql,azure-cloud-config

flow: |
  code(1);
  for (let ServerData of iterate(template.serverList)) {
    ServerData = JSON.parse(ServerData);
    set("name", ServerData.Name);
    set("resourceGroup", ServerData.ResourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az postgres server list --output json --query '[*].{"Name":name,"ResourceGroup":resourceGroup}'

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
      az postgres server show --name "$name" --resource-group "$resourceGroup" --query 'infrastructureEncryption'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"Disabled"'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have double encryption enabled"'
# digest: 4a0a0047304502202b31db846d675076611ec761ec07d4ac1dbbad3afe67ca6cbaa2a877d30f9b35022100b8c91575335d2e85e2f2d9800413eab6ca73ae96a13c6bdee2d655856a7b18f9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-postgres-double-encryption-disabled-azure-postgresql-single-server-double-encryption.yaml`](../../pocs/2025/2025_azure-postgres-double-encryption-disabled-azure-postgresql-single-server-double-encryption.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-double-encryption-disabled.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/azure/azure-postgres-double-encryption-disabled.yaml
- https://learn.microsoft.com/en-us/azure/postgresql/security/security-configure-data-encryption
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/postgresql-double-encryption.html
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L1.audit:9158fc7c7d68de4720987febf24f86f5
- https://support.icompaas.com/support/solutions/articles/62000234799-enable-infrastructure-double-encryption-on-azure-postgresql-single-server-for-enhanced-data-protectio
- https://www.azadvertizer.net/azpolicyadvertizer/24fba194-95d6-48c0-aea7-f65bf859c598.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
