---
title: 'azure-postgres-allow-azure-services-disabled: Azure PostgreSQL Access From Azure Services Disabled'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: Azure PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-allow-azure-services-disabled.yaml
biupoc_url: https://poc.biu.life/ti/N4uZ_GH4xdN3EgDCcNUCrpcsEauIyq6Z0WgvqLpQxW5GKmw2ndU2YzRVE7Qhtm4lNIPXGACLZHHmkkKDYPXIQDYwYiHbutPrzqzGDrI8_7TQ-l2GQOxUeNRWpniyr8Y
references:
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:717c114b48350a2bc78fa52848774447
- https://learn.microsoft.com/en-us/azure/postgresql/network/how-to-networking-servers-deployed-public-access-disable-public-access
- https://docs.datadoghq.com/security/default_rules/def-000-rdc/
- https://stackoverflow.com/questions/50715724/cant-connect-from-azure-resource-to-azure-database-for-postgres-server
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-allow-azure-services-postgresql-server/
- https://www.azadvertizer.net/azpolicyadvertizer/b52376f7-9612-48a1-81cd-1ffe4b61032c.html
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.PostgreSQL.AllowAzureAccess/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-allow-access-to-azure-services-for-postgresql-database-server-is-disabled
- https://support.icompaas.com/support/solutions/articles/62000234798-disable-allow-access-to-azure-services-on-azure-postgresql-servers-to-limit-network-exposure
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-postgres-allow-azure-services-disabled: Azure PostgreSQL Access From Azure Services Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N4uZ_GH4xdN3EgDCcNUCrpcsEauIyq6Z0WgvqLpQxW5GKmw2ndU2YzRVE7Qhtm4lNIPXGACLZHHmkkKDYPXIQDYwYiHbutPrzqzGDrI8_7TQ-l2GQOxUeNRWpniyr8Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the access from Microsoft Azure cloud services to Azure Database for PostgreSQL servers is disabled in order to secure access to PostgreSQL databases by allowing access from trusted Virtual Networks (Vnets) only.

## PoC

```yaml
id: azure-postgres-allow-azure-services-disabled
info:
  name: Azure PostgreSQL Access From Azure Services Disabled
  author: princechaddha
  severity: high
  description: |
    Ensure that the access from Microsoft Azure cloud services to Azure Database for PostgreSQL servers is disabled in order to secure access to PostgreSQL databases by allowing access from trusted Virtual Networks (Vnets) only.
  impact: |
    Not restricting access to Azure Database for PostgreSQL servers from Azure services can expose sensitive database resources to potentially malicious traffic from within Azure, increasing the risk of breaches and data exposure.
  remediation: |
    Configure firewall rules to disable the "Allow access to Azure services" setting for Azure PostgreSQL Database servers to restrict access to trusted sources only.
  reference:
    - https://docs.microsoft.com/en-us/azure/postgresql/concepts-firewall-rules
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
      az postgres server list --output json --query '[*].{"name":name,"resourceGroup":resourceGroup}'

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
      az postgres server firewall-rule list --server "$name" --resource-group "$resourceGroup" --query '[*].{"ruleName":name,"startIpAddress":startIpAddress,"endIpAddress":endIpAddress}'

    matchers:
      - type: word
        words:
          - '"ruleName": "AllowAllWindowsAzureIps"'
          - 'startIpAddress": "0.0.0.0"'
          - '"endIpAddress": "0.0.0.0"'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " allows access to Azure services"'
# digest: 4b0a00483046022100ebc86908f7f187db5ef901fa397b3c11463c42b009dc3948448a5b1b00a9a7ae022100bf65c7b41d1ca5f05644d08dba6932be098d4b425c98ea65f5f2d0f27db0a4da:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-postgres-allow-azure-services-disabled-azure-postgresql-access-from-azure-services-d.yaml`](../../pocs/2025/2025_azure-postgres-allow-azure-services-disabled-azure-postgresql-access-from-azure-services-d.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-allow-azure-services-disabled.yaml
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:717c114b48350a2bc78fa52848774447
- https://learn.microsoft.com/en-us/azure/postgresql/network/how-to-networking-servers-deployed-public-access-disable-public-access
- https://docs.datadoghq.com/security/default_rules/def-000-rdc/
- https://stackoverflow.com/questions/50715724/cant-connect-from-azure-resource-to-azure-database-for-postgres-server
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-allow-azure-services-postgresql-server/
- https://www.azadvertizer.net/azpolicyadvertizer/b52376f7-9612-48a1-81cd-1ffe4b61032c.html
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.PostgreSQL.AllowAzureAccess/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-allow-access-to-azure-services-for-postgresql-database-server-is-disabled
- https://support.icompaas.com/support/solutions/articles/62000234798-disable-allow-access-to-azure-services-on-azure-postgresql-servers-to-limit-network-exposure
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
