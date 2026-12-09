---
title: 'azure-postgresql-ssl-enforcement: Azure PostgreSQL SSL Enforcement Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: Azure PostgreSQL SSL Enforcement
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgresql-ssl-enforcement.yaml
biupoc_url: https://poc.biu.life/ti/kfUTkEQKMxViaZoqOkXUKBOp2bJwV5GQGj2__ZB2q8gflRxOT8DN_9op03n_psOhtxelHsva3ySmShq6qp6I_VgQVdK1Lve87MkGKvZ5tBV1AZC5XfU
references:
- https://orca.security/resources/blog/azure-postgresql-flexible-server-ssl-enforcement-disabled/
- https://www.azadvertizer.net/azpolicyadvertizer/d158790f-bfb0-486c-8631-2dc6b4e8e6af.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/azure/postgres_enforce_ssl_connection_disabled/
- https://learn.microsoft.com/en-us/azure/postgresql/security/security-tls-how-to-connect
- https://learn.microsoft.com/en-us/answers/questions/312322/azure-database-for-postgresql-ssl-enabling
- https://cloud-kb.sentinelone.com/enforce-postgresql-ssl-connection-disabled
- https://zeeshan.net/how-to-resolve-ssl-enforcement-issues-in-azure-database-for-mysql-and-postgresql/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:846c3307c55d36954a2eadfeddfb81de
- https://learn.microsoft.com/en-us/azure/postgresql/security/security-tls
- https://support.icompaas.com/support/solutions/articles/62000234790-enforce-ssl-connections-on-azure-postgresql-servers-to-secure-data-in-transit
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-10
- https://stackoverflow.com/questions/44031721/why-does-connection-to-my-postgres-server-in-azure-fail-if-my-app-does-not-have
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-postgresql-ssl-enforcement: Azure PostgreSQL SSL Enforcement Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kfUTkEQKMxViaZoqOkXUKBOp2bJwV5GQGj2__ZB2q8gflRxOT8DN_9op03n_psOhtxelHsva3ySmShq6qp6I_VgQVdK1Lve87MkGKvZ5tBV1AZC5XfU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure PostgreSQL SSL Enforcement
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure PostgreSQL server data is encrypted in transit in order to meet security and compliance requirements. In-transit encryption helps prevent unauthorized users from getting access to critical data available in your Azure PostgreSQL databases.

## PoC

```yaml
id: azure-postgresql-ssl-enforcement
info:
  name: Azure PostgreSQL SSL Enforcement Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure PostgreSQL server data is encrypted in transit in order to meet security and compliance requirements. In-transit encryption helps prevent unauthorized users from getting access to critical data available in your Azure PostgreSQL databases.
  impact: |
    Failure to enable SSL enforcement for PostgreSQL servers can lead to data being intercepted and read by unauthorized parties during transit, posing significant security and compliance risks.
  remediation: |
    Enable SSL enforcement on all Azure PostgreSQL servers to ensure that data is encrypted in transit and protected from unauthorized access.
  reference:
    - https://docs.microsoft.com/en-us/azure/postgresql/concepts-ssl-connection-security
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
      az postgres server show --name "$name" --resource-group "$resourceGroup" --query sslEnforcement

    matchers:
      - type: word
        words:
          - '"Disabled"'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " has SSL disabled"'
# digest: 4a0a00473045022100e5427e7b91398ad0aca45dd078c4c3ed87ba54d3be73047111729f224dd429b002205fb2b264a0620eb8c481e4a63ef99c60f01f6e7b354b6abfb02cab1390d85a01:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-postgresql-ssl-enforcement-azure-postgresql-ssl-enforcement-not-enabled.yaml`](../../pocs/2025/2025_azure-postgresql-ssl-enforcement-azure-postgresql-ssl-enforcement-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgresql-ssl-enforcement.yaml
- https://orca.security/resources/blog/azure-postgresql-flexible-server-ssl-enforcement-disabled/
- https://www.azadvertizer.net/azpolicyadvertizer/d158790f-bfb0-486c-8631-2dc6b4e8e6af.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/azure/postgres_enforce_ssl_connection_disabled/
- https://learn.microsoft.com/en-us/azure/postgresql/security/security-tls-how-to-connect
- https://learn.microsoft.com/en-us/answers/questions/312322/azure-database-for-postgresql-ssl-enabling
- https://cloud-kb.sentinelone.com/enforce-postgresql-ssl-connection-disabled
- https://zeeshan.net/how-to-resolve-ssl-enforcement-issues-in-azure-database-for-mysql-and-postgresql/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:846c3307c55d36954a2eadfeddfb81de
- https://learn.microsoft.com/en-us/azure/postgresql/security/security-tls
- https://support.icompaas.com/support/solutions/articles/62000234790-enforce-ssl-connections-on-azure-postgresql-servers-to-secure-data-in-transit
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-10
- https://stackoverflow.com/questions/44031721/why-does-connection-to-my-postgres-server-in-azure-fail-if-my-app-does-not-have
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
