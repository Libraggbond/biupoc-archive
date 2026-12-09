---
title: 'azure-postgresql-geo-backup-disabled: Azure PostgreSQL Geo-Redundant Backup Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: Azure PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgresql-geo-backup-disabled.yaml
biupoc_url: https://poc.biu.life/ti/aY9TJmcbVC-k9xy8tucMeVePOmYSuCgpehAlBdP75R8GFxKItg2tAB63SdwtVs2Lw3CCZyGQymVllGqWJ6Xp6PxVW2_ePAKs1lGsdjkqRUKPL24yCNBTjTgPfdx_XzOT_q0
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-azure-postgresql-flexible-server-enables-geo-redundant-backups
- https://orca.security/resources/blog/azure-postgresql-server-geo-redundant-backups-is-disabled/
- https://www.azadvertizer.net/azpolicyadvertizer/48af4db5-9b8b-401c-8e74-076be876a430.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/enable-geo-redundant-backups.html
- https://avd.aquasec.com/misconfig/azure/postgresql-server/enable-geo-redundant-backups/
- https://learn.microsoft.com/en-us/azure/postgresql/backup-restore/how-to-restore-paired-region
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.PostgreSQL.GeoRedundantBackup/
- https://learn.microsoft.com/en-us/azure/postgresql/backup-restore/concepts-geo-disaster-recovery
- https://cloud-kb.sentinelone.com/geo-redundant-backups-disabled
- https://docs.moderne.io/user-documentation/recipes/recipe-catalog/terraform/azure/enablegeoredundantbackupsonpostgresqlserver/
---

# azure-postgresql-geo-backup-disabled: Azure PostgreSQL Geo-Redundant Backup Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aY9TJmcbVC-k9xy8tucMeVePOmYSuCgpehAlBdP75R8GFxKItg2tAB63SdwtVs2Lw3CCZyGQymVllGqWJ6Xp6PxVW2_ePAKs1lGsdjkqRUKPL24yCNBTjTgPfdx_XzOT_q0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure PostgreSQL database servers have geo-redundant backups enabled, to allow you to restore your PostgreSQL servers to a different Azure region in the event of a regional outage or a disaster.

## PoC

```yaml
id: azure-postgresql-geo-backup-disabled
info:
  name: Azure PostgreSQL Geo-Redundant Backup Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that your Microsoft Azure PostgreSQL database servers have geo-redundant backups enabled, to allow you to restore your PostgreSQL servers to a different Azure region in the event of a regional outage or a disaster.
  impact: |
    Not having geo-redundant backups enabled can lead to data loss in the event of regional failures, affecting disaster recovery capabilities.
  remediation: |
    Enable geo-redundant backups in the Azure portal or use Azure CLI to update your PostgreSQL server's backup configuration to enable geo-redundancy.
  reference:
    - https://docs.microsoft.com/en-us/azure/postgresql/concepts-backup
  tags: cloud,devops,azure,microsoft,postgresql,azure-cloud-config

flow: |
  code(1);
  for (let ServerData of iterate(template.serverList)) {
    ServerData = JSON.parse(ServerData);
    set("name", ServerData.name);
    set("resourceGroup", ServerData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az postgres server list --output json --query '[*].{"name":name, "resourceGroup":resourceGroup}'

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
      az postgres server show --name "$name" --resource-group "$resourceGroup" --query 'storageProfile.geoRedundantBackup'

    matchers:
      - type: word
        words:
          - '"Disabled"'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have geo-redundant backups enabled"'
# digest: 490a004630440220150341d6f4e33f0cd8d822d5e0105798567a5bb64cb8c3a08c6167c77731fead0220675f54c54d43e0fac3ebabf0c1381b6eca056b9ca8768880064d192d296b0ba1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-postgresql-geo-backup-disabled-azure-postgresql-geo-redundant-backup-not-enabled.yaml`](../../pocs/2025/2025_azure-postgresql-geo-backup-disabled-azure-postgresql-geo-redundant-backup-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgresql-geo-backup-disabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-azure-postgresql-flexible-server-enables-geo-redundant-backups
- https://orca.security/resources/blog/azure-postgresql-server-geo-redundant-backups-is-disabled/
- https://www.azadvertizer.net/azpolicyadvertizer/48af4db5-9b8b-401c-8e74-076be876a430.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/enable-geo-redundant-backups.html
- https://avd.aquasec.com/misconfig/azure/postgresql-server/enable-geo-redundant-backups/
- https://learn.microsoft.com/en-us/azure/postgresql/backup-restore/how-to-restore-paired-region
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.PostgreSQL.GeoRedundantBackup/
- https://learn.microsoft.com/en-us/azure/postgresql/backup-restore/concepts-geo-disaster-recovery
- https://cloud-kb.sentinelone.com/geo-redundant-backups-disabled
- https://docs.moderne.io/user-documentation/recipes/recipe-catalog/terraform/azure/enablegeoredundantbackupsonpostgresqlserver/
