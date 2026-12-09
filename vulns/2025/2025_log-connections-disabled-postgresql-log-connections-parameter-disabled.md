---
title: 'log-connections-disabled: PostgreSQL "log_connections" Parameter - Disabled'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/log-connections-disabled.yaml
biupoc_url: https://poc.biu.life/ti/BSMHO5BueR5Al3y3-lJsGDkTEZ73tROKvlFgMPm3EG6ZbtzVBBH9L0vecDyAuXqY0jOBSrEKLQyfvXbtb4VNH7pn_08nYiCLoMGayXU5PguiwGqcEw
references:
- https://cloud-kb.sentinelone.com/log-connections-disabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/log-connections.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-12
- https://www.azadvertizer.net/azpolicyadvertizer/eb6f77b9-bd53-4e35-a23d-7f65d5f0e442.html
- https://aquasecurity.github.io/tfsec/v1.0.0-rc.4/checks/azure/database/postgres-configuration-log-connections/
- https://docs.kics.io/2.0.0/queries/azureresourcemanager-queries/azure/e69bda39-e1e2-47ca-b9ee-b6531b23aedd
- https://postgresqlco.nf/doc/en/param/log_connections/
- https://www.binadox.com/blog/binadox-article-log-connections/
- https://orca.security/resources/blog/postgresql-instance-with-log-connections-flag-disabled/
- https://cloud-kb.sentinelone.com/postgresql-connection-logs-disabled
- https://www.postgresql.org/docs/current/runtime-config-logging.html
---

# log-connections-disabled: PostgreSQL "log_connections" Parameter - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BSMHO5BueR5Al3y3-lJsGDkTEZ73tROKvlFgMPm3EG6ZbtzVBBH9L0vecDyAuXqY0jOBSrEKLQyfvXbtb4VNH7pn_08nYiCLoMGayXU5PguiwGqcEw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The log_connections parameter in PostgreSQL is disabled, meaning the database does not log new client connections. This may limit the ability to monitor and track when clients connect to the database for security and auditing purposes.

## PoC

```yaml
id: log-connections-disabled

info:
  name: PostgreSQL "log_connections" Parameter - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    The log_connections parameter in PostgreSQL is disabled, meaning the database does not log new client connections. This may limit the ability to monitor and track when clients connect to the database for security and auditing purposes.
  reference:
    - https://www.alibabacloud.com/help/en/rds/apsaradb-rds-for-postgresql/use-a-parameter-template-to-configure-the-parameters-of-apsaradb-rds-for-postgresql-instances
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RDS/enable-log-connections-for-postgresql.html
  metadata:
    max-request: 2
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,alibaba-rds

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for(let DBInstanceId of iterate(template.dbinstanceid)){
    set("instance", DBInstanceId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun rds DescribeDBInstances --region $region

    extractors:
      - type: json
        name: dbinstanceid
        internal: true
        json:
          - '.Items.DBInstance[].DBInstanceId'

  - engine:
      - sh
      - bash

    source: |
      aliyun rds DescribeParameters --DBInstanceId $dbinstanceid --region $region | jq -r '.RunningParameters.DBInstanceParameter[] | select(.ParameterName == "log_connections") | {ParameterName, ParameterValue}'

    matchers:
      - type: word
        words:
          - '"ParameterValue": "off"'
          - '"ParameterName": "log_connections"'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'instance + " RDS log_connections Parameter for PostgreSQL Database Instances "'
# digest: 4a0a00473045022078a4e044bf6cf5e47d63412049b74edf9c64b7f42127e7475656e08cc5e206ef022100a1e5174f0f1daf3fc9e6a8a3c2b496601a3832b61f19bdf35f71aa0922bcd22f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_log-connections-disabled-postgresql-log-connections-parameter-disabled.yaml`](../../pocs/2025/2025_log-connections-disabled-postgresql-log-connections-parameter-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/log-connections-disabled.yaml
- https://cloud-kb.sentinelone.com/log-connections-disabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/log-connections.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-12
- https://www.azadvertizer.net/azpolicyadvertizer/eb6f77b9-bd53-4e35-a23d-7f65d5f0e442.html
- https://aquasecurity.github.io/tfsec/v1.0.0-rc.4/checks/azure/database/postgres-configuration-log-connections/
- https://docs.kics.io/2.0.0/queries/azureresourcemanager-queries/azure/e69bda39-e1e2-47ca-b9ee-b6531b23aedd
- https://postgresqlco.nf/doc/en/param/log_connections/
- https://www.binadox.com/blog/binadox-article-log-connections/
- https://orca.security/resources/blog/postgresql-instance-with-log-connections-flag-disabled/
- https://cloud-kb.sentinelone.com/postgresql-connection-logs-disabled
- https://www.postgresql.org/docs/current/runtime-config-logging.html
