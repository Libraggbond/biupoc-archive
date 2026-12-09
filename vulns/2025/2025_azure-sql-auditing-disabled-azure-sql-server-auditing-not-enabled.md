---
title: 'azure-sql-auditing-disabled: Azure SQL Server Auditing Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure SQL Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-auditing-disabled.yaml
biupoc_url: https://poc.biu.life/ti/X1IfG45sQjKS9qJM3vZ3dWG7iJMQemrpeQsrAUbRfrZTWhCAJtE1MFIFfuaZaBX8HFdsFDxVsD-4Bwcvwp3gEXV3XWJ3YntruGs-K9T_qdY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-auditing-disabled.yaml
- https://learn.microsoft.com/en-us/azure/azure-sql/database/auditing-setup?view=azuresql
- https://www.azadvertizer.net/azpolicyadvertizer/a6fb4358-5bf4-4ad7-ba82-2cd2f41ce5e9.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-logging-policies/bc-azr-logging-2
- https://learn.microsoft.com/en-us/azure/azure-sql/database/auditing-overview?view=azuresql
- https://charbelnemnom.com/enable-azure-sql-auditing-with-azure-policy/
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-and-configure-auditing-in-azure-sql-database/view
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L1.audit:60b3f92d5fd91673449a3845aad2b0f2
---

# azure-sql-auditing-disabled: Azure SQL Server Auditing Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X1IfG45sQjKS9qJM3vZ3dWG7iJMQemrpeQsrAUbRfrZTWhCAJtE1MFIFfuaZaBX8HFdsFDxVsD-4Bwcvwp3gEXV3XWJ3YntruGs-K9T_qdY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure SQL Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "Auditing" feature is enabled within your Microsoft Azure SQL server configuration settings in order to monitor your SQL databases for security, compliance, and troubleshooting purposes. Microsoft Azure allows an SQL server to be created as a service. Enabling auditing at the server level ensures that all existing and newly created databases on that SQL server are audited.

## PoC

```yaml
id: azure-sql-auditing-disabled
info:
  name: Azure SQL Server Auditing Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "Auditing" feature is enabled within your Microsoft Azure SQL server configuration settings in order to monitor your SQL databases for security, compliance, and troubleshooting purposes. Microsoft Azure allows an SQL server to be created as a service. Enabling auditing at the server level ensures that all existing and newly created databases on that SQL server are audited.
  impact: |
    Failing to enable auditing for SQL servers can compromise security and compliance by missing critical monitoring on database activities.
  remediation: |
    Enable the "Auditing" feature in Azure SQL server settings to ensure comprehensive monitoring and compliance across all databases.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-sql/database/auditing-overview
  tags: cloud,devops,azure,microsoft,sql,azure-cloud-config

flow: |
  code(1);
  for (let ServerData of iterate(template.serverList)) {
    ServerData = JSON.parse(ServerData);
    set("name", ServerData.ServerName);
    set("resourceGroup", ServerData.ResourceGroupName);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az sql server list --query '[*].{"ServerName":name,"ResourceGroupName":resourceGroup}' --output json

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
      az sql server audit-policy show --name "$name" --resource-group "$resourceGroup" --query '{"AuditState":state}' --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"Disabled"'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have auditing enabled"'
# digest: 4b0a0048304602210093b615990fddbb4a6e6f31a32819c3ca2f76aa5b45cadc0af55f3275c8bbd1480221008ac56666456c1e82d2a4aa22a8903b5f9b69f17ae7fbbe22e7507d4ae3dd1199:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-sql-auditing-disabled-azure-sql-server-auditing-not-enabled.yaml`](../../pocs/2025/2025_azure-sql-auditing-disabled-azure-sql-server-auditing-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-auditing-disabled.yaml
- https://learn.microsoft.com/en-us/azure/azure-sql/database/auditing-setup?view=azuresql
- https://www.azadvertizer.net/azpolicyadvertizer/a6fb4358-5bf4-4ad7-ba82-2cd2f41ce5e9.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-logging-policies/bc-azr-logging-2
- https://learn.microsoft.com/en-us/azure/azure-sql/database/auditing-overview?view=azuresql
- https://charbelnemnom.com/enable-azure-sql-auditing-with-azure-policy/
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-and-configure-auditing-in-azure-sql-database/view
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L1.audit:60b3f92d5fd91673449a3845aad2b0f2
