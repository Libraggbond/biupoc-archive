---
title: 'azure-postgres-log-duration-disabled: Azure PostgreSQL Log Duration Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: azure postgres
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-log-duration-disabled.yaml
biupoc_url: https://poc.biu.life/ti/JZgsohAS1iw3tkskifvVd9gO9vSDk3xSKPqLQA9NrxF_jDoSm5kMH81JWeRRXZu7UcdmzQGW1nzFEiwrfxtCS4cRd4bM9KBfRZG-wcIGJsuqmnTTTzWE54Q
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-log-duration-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://www.azadvertizer.net/azpolicyadvertizer/eb6f77b9-bd53-4e35-a23d-7f65d5f0e8f3.html
- https://learn.microsoft.com/en-us/azure/postgresql/monitor/concepts-logging
- https://techcommunity.microsoft.com/blog/adforpostgresql/enable-slow-query-logging-in-azure-database-for-postgresql/3639626
- https://www.cloudanix.com/docs/azure/audit/azuresqlaudit/rules/azure_audit_postgressql_enable_log_duration
- https://github.com/MicrosoftDocs/azure-databases-docs/blob/main/articles/postgresql/monitor/how-to-configure-server-logs.md
---

# azure-postgres-log-duration-disabled: Azure PostgreSQL Log Duration Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JZgsohAS1iw3tkskifvVd9gO9vSDk3xSKPqLQA9NrxF_jDoSm5kMH81JWeRRXZu7UcdmzQGW1nzFEiwrfxtCS4cRd4bM9KBfRZG-wcIGJsuqmnTTTzWE54Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure postgres
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "log_duration" server parameter is enabled for all PostgreSQL database servers created in your Microsoft Azure cloud account. Once enabled, the "log_duration" parameter allows recording the duration of each completed PostgreSQL statement. Only users with administrative privileges can change this setting within Azure PostgreSQL server configuration. For database clients using extended query protocol, the duration of the "Parse", "Bind", and "Execute" steps is logged independently.

## PoC

```yaml
id: azure-postgres-log-duration-disabled
info:
  name: Azure PostgreSQL Log Duration Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that "log_duration" server parameter is enabled for all PostgreSQL database servers created in your Microsoft Azure cloud account. Once enabled, the "log_duration" parameter allows recording the duration of each completed PostgreSQL statement. Only users with administrative privileges can change this setting within Azure PostgreSQL server configuration. For database clients using extended query protocol, the duration of the "Parse", "Bind", and "Execute" steps is logged independently.
  impact: |
    Disabling the "log_duration" parameter prevents logging of query execution times, which is crucial for performance analysis and security auditing.
  remediation: |
    Enable the "log_duration" parameter in Azure PostgreSQL server configurations to ensure comprehensive logging of query durations for security and performance analysis.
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
      az postgres server configuration show --server-name "$name" --resource-group "$resourceGroup" --name log_duration --query 'value'

    matchers:
      - type: word
        words:
          - 'off'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " has log_duration disabled"'
# digest: 490a0046304402203017e10950a2d5cbbde2b8b1e6ea6c3873156078d5fbafedd35fc4f89be9bbc1022030a6361e9ad0b311afbe10e74e29841c1ebfd6bb4f3e6b96f12d0f4859762c73:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-postgres-log-duration-disabled-azure-postgresql-log-duration-not-enabled.yaml`](../../pocs/2025/2025_azure-postgres-log-duration-disabled-azure-postgresql-log-duration-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-log-duration-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://www.azadvertizer.net/azpolicyadvertizer/eb6f77b9-bd53-4e35-a23d-7f65d5f0e8f3.html
- https://learn.microsoft.com/en-us/azure/postgresql/monitor/concepts-logging
- https://techcommunity.microsoft.com/blog/adforpostgresql/enable-slow-query-logging-in-azure-database-for-postgresql/3639626
- https://www.cloudanix.com/docs/azure/audit/azuresqlaudit/rules/azure_audit_postgressql_enable_log_duration
- https://github.com/MicrosoftDocs/azure-databases-docs/blob/main/articles/postgresql/monitor/how-to-configure-server-logs.md
