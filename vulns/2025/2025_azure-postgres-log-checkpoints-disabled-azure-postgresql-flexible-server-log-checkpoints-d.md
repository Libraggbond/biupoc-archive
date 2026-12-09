---
title: 'azure-postgres-log-checkpoints-disabled: Azure PostgreSQL Flexible Server log_checkpoints Disabled'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: Azure PostgreSQL Flexible Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-log-checkpoints-disabled.yaml
biupoc_url: https://poc.biu.life/ti/kjI9p22EoLSJzjVJAJd4i3TaoSZAJhou89kRGN-q1LOY6sbTp6rdR9fdXh-7kMCsY2Rs8wcaHH48jAVvoZ_kn9Ir_pKmybSMmD8eFtTduRPxBFR_TQeDpVxyMp7UrqTE4SewFA
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/log-checkpoints-flexible-servers.html
- https://www.binadox.com/blog/binadox-article-log-checkpoints-flexible-servers/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-11
- https://support.kawach.ai/checks/azure/postgresql-flexible-servers/enable-log-checkpoints/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/log-checkpoints.html
- https://help.drata.com/en/articles/10375748-test-257-azure-postgresql-database-server-log-checkpoints
- https://support.icompaas.com/support/solutions/articles/62000229879-ensure-server-parameter-log-checkpoints-is-set-to-on-for-postgresql-database-server
- https://hub.guardrails.turbot.com/mods/azure/resources/azure-postgresql/flexibleServer
- https://www.azadvertizer.net/azpolicyadvertizer/7a2deb93-6f4f-4668-8697-be314e342085.html
- https://cloudanix.com/docs/azure/audit/azuresqlaudit/rules/azure_audit_postgressql_enable_log_checkpoints_flexible_servers
- https://www.azadvertizer.net/azpolicyadvertizer/70be9e12-c935-49ac-9bd8-fd64b85c1f87.html
---

# azure-postgres-log-checkpoints-disabled: Azure PostgreSQL Flexible Server log_checkpoints Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kjI9p22EoLSJzjVJAJd4i3TaoSZAJhou89kRGN-q1LOY6sbTp6rdR9fdXh-7kMCsY2Rs8wcaHH48jAVvoZ_kn9Ir_pKmybSMmD8eFtTduRPxBFR_TQeDpVxyMp7UrqTE4SewFA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure PostgreSQL Flexible Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "log_checkpoints" server parameter is enabled for all PostgreSQL flexible database servers available within your Microsoft Azure cloud account. The "log_checkpoints" parameter allows checkpoints and restart points to be logged in the Azure PostgreSQL server log.

## PoC

```yaml
id: azure-postgres-log-checkpoints-disabled
info:
  name: Azure PostgreSQL Flexible Server log_checkpoints Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that "log_checkpoints" server parameter is enabled for all PostgreSQL flexible database servers available within your Microsoft Azure cloud account. The "log_checkpoints" parameter allows checkpoints and restart points to be logged in the Azure PostgreSQL server log.
  impact: |
    Disabling "log_checkpoints" can prevent logging of critical events such as checkpoints and restarts, which are important for troubleshooting and ensuring the reliability of the database service.
  remediation: |
    Enable the "log_checkpoints" parameter for your Azure PostgreSQL flexible servers to ensure critical operational events are logged.
  reference:
    - https://docs.microsoft.com/en-us/azure/postgresql/flexible-server/concepts-server-parameters
  tags: cloud,devops,azure,microsoft,postgres,azure-cloud-config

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
      az postgres flexible-server list --output json --query '[*].{"name":name,"resourceGroup":resourceGroup}'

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
      az postgres flexible-server parameter show --server-name "$name" --resource-group "$resourceGroup" --name log_checkpoints --query 'value'

    matchers:
      - type: word
        words:
          - 'off'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " has log_checkpoints disabled"'
# digest: 4b0a00483046022100ff51c0676036fed0241fc1148d1c7e11b1589a29d0954cacfd480a70110e4d29022100f84dedcbcfeadfeb67790ad852b71858152d915f3fdd2a3e512fe1fa74c88aa9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-postgres-log-checkpoints-disabled-azure-postgresql-flexible-server-log-checkpoints-d.yaml`](../../pocs/2025/2025_azure-postgres-log-checkpoints-disabled-azure-postgresql-flexible-server-log-checkpoints-d.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-log-checkpoints-disabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/log-checkpoints-flexible-servers.html
- https://www.binadox.com/blog/binadox-article-log-checkpoints-flexible-servers/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-11
- https://support.kawach.ai/checks/azure/postgresql-flexible-servers/enable-log-checkpoints/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/log-checkpoints.html
- https://help.drata.com/en/articles/10375748-test-257-azure-postgresql-database-server-log-checkpoints
- https://support.icompaas.com/support/solutions/articles/62000229879-ensure-server-parameter-log-checkpoints-is-set-to-on-for-postgresql-database-server
- https://hub.guardrails.turbot.com/mods/azure/resources/azure-postgresql/flexibleServer
- https://www.azadvertizer.net/azpolicyadvertizer/7a2deb93-6f4f-4668-8697-be314e342085.html
- https://cloudanix.com/docs/azure/audit/azuresqlaudit/rules/azure_audit_postgressql_enable_log_checkpoints_flexible_servers
- https://www.azadvertizer.net/azpolicyadvertizer/70be9e12-c935-49ac-9bd8-fd64b85c1f87.html
