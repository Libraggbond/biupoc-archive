---
title: 'azure-postgres-log-connections-disabled: Azure PostgreSQL Log Connections Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: Azure PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-log-connections-disabled.yaml
biupoc_url: https://poc.biu.life/ti/xWsccROJa0zfBwg_5OATAw35vywQw822DilvQTGq5HWPRgInfscjd_VXNL0FCSv2F9OsYIC0Lej_9XEhC3HI_nWZmrtI8NAvgHEENtXerwVkORuotoYyKpn0yzY
references:
- https://orca.security/resources/blog/azure-postgresql-flexible-server-not-logging-connections/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/log-connections.html
- https://learn.microsoft.com/en-us/answers/questions/2148485/enable-connections-logs-on-azure-database-for-post
- https://aquasecurity.github.io/tfsec/v1.0.0-rc.4/checks/azure/database/postgres-configuration-log-connections/
- https://www.azadvertizer.net/azpolicyadvertizer/eb6f77b9-bd53-4e35-a23d-7f65d5f0e442.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-12
- https://support.kawach.ai/checks/azure/postgresql-flexible-servers/enable-connection-logging/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-log-connections-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-postgres-log-connections-disabled: Azure PostgreSQL Log Connections Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xWsccROJa0zfBwg_5OATAw35vywQw822DilvQTGq5HWPRgInfscjd_VXNL0FCSv2F9OsYIC0Lej_9XEhC3HI_nWZmrtI8NAvgHEENtXerwVkORuotoYyKpn0yzY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "log_connections" server parameter is enabled for all PostgreSQL database servers available in your Microsoft Azure cloud account. The "log_connections" parameter allows each attempted connection to the database server to be logged, including successful client authentication requests. Only Azure users with administrative privileges can change this parameter at session start, and it cannot be changed during an access session.

## PoC

```yaml
id: azure-postgres-log-connections-disabled
info:
  name: Azure PostgreSQL Log Connections Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that "log_connections" server parameter is enabled for all PostgreSQL database servers available in your Microsoft Azure cloud account. The "log_connections" parameter allows each attempted connection to the database server to be logged, including successful client authentication requests. Only Azure users with administrative privileges can change this parameter at session start, and it cannot be changed during an access session.
  impact: |
    Disabling "log_connections" prevents logging of connection attempts to the PostgreSQL servers, which can hinder security monitoring and compliance.
  remediation: |
    Enable the "log_connections" server parameter for all Azure PostgreSQL servers to ensure that all connection attempts are logged, enhancing security monitoring capabilities.
  reference:
    - https://docs.microsoft.com/en-us/azure/postgresql/concepts-server-logs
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
      az postgres server configuration show --server-name "$name" --resource-group "$resourceGroup" --name log_connections --query 'value'

    matchers:
      - type: word
        words:
          - 'off'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have log_connections enabled"'
# digest: 4a0a00473045022100d279ce1eb469c19b0af3d317ea8d951041fd2dbbb67ae9da4152f5040553970c02203c3931d153d646c665fcce2eebba7213e8f2b7c19fda479ba4daa697562cc38c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-postgres-log-connections-disabled-azure-postgresql-log-connections-not-enabled.yaml`](../../pocs/2025/2025_azure-postgres-log-connections-disabled-azure-postgresql-log-connections-not-enabled.yaml)


## 参考链接

- https://orca.security/resources/blog/azure-postgresql-flexible-server-not-logging-connections/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/log-connections.html
- https://learn.microsoft.com/en-us/answers/questions/2148485/enable-connections-logs-on-azure-database-for-post
- https://aquasecurity.github.io/tfsec/v1.0.0-rc.4/checks/azure/database/postgres-configuration-log-connections/
- https://www.azadvertizer.net/azpolicyadvertizer/eb6f77b9-bd53-4e35-a23d-7f65d5f0e442.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-12
- https://support.kawach.ai/checks/azure/postgresql-flexible-servers/enable-connection-logging/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-log-connections-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
