---
title: 'mssql-audit-disabled: Microsoft SQLServer Database Instances - SQL Auditing Disabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Microsoft SQL Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/mssql-audit-disabled.yaml
biupoc_url: https://poc.biu.life/ti/pBjRBXmAGyGeCx-r-nca59XlME9CieYXK0UROm4KS8SkAKURIZ9lbbeTzHUIbdyF5yV-Rzy-vS3P2-TUSKL3BWY1mn8FJEmpb_219UWI9KBr0xwScs9aIep0ken7eM6RbuuX
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/mssql/mssql-audit-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://learn.microsoft.com/en-us/sql/relational-databases/security/auditing/sql-server-audit-database-engine
- https://github.com/projectdiscovery/nuclei-templates
---

# mssql-audit-disabled: Microsoft SQLServer Database Instances - SQL Auditing Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pBjRBXmAGyGeCx-r-nca59XlME9CieYXK0UROm4KS8SkAKURIZ9lbbeTzHUIbdyF5yV-Rzy-vS3P2-TUSKL3BWY1mn8FJEmpb_219UWI9KBr0xwScs9aIep0ken7eM6RbuuX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Microsoft SQL Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SQL auditing is disabled on the MySQL database instances, meaning activities such as user queries and connection events are not logged. This may hinder the ability to track database activity, detect suspicious behavior, and comply with security auditing requirements.

## PoC

```yaml
id: mssql-audit-disabled

info:
  name: Microsoft SQLServer Database Instances - SQL Auditing Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    SQL auditing is disabled on the MySQL database instances, meaning activities such as user queries and connection events are not logged. This may hinder the ability to track database activity, detect suspicious behavior, and comply with security auditing requirements.
  reference:
    - https://www.alibabacloud.com/help/en/rds/apsaradb-rds-for-mysql/use-the-sql-explorer-and-audit-feature-on-an-apsaradb-rds-for-mysql-instance
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RDS/enable-sql-server-audit-logs.html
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
      aliyun rds DescribeDBInstances --Engine SQLServer --region $region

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
      aliyun rds DescribeSQLCollectorPolicy --DBInstanceId $dbinstanceid --region $region

    matchers:
      - type: word
        words:
          - '"SQLCollectorStatus": "Disabled"'

    extractors:
      - type: dsl
        dsl:
          - 'instance + " Microsoft SQLServer Database Instances SQL Auditing Disabled "'
# digest: 4b0a00483046022100b12f7027262fdb72ae5cb4dda1491d4326f5236a6583ffc7ed3852b8810adc10022100d5ee7c6f58d43a06e8d8ae7eb554c286a67b07532971aa659d4ed79a8dfd5467:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mssql-audit-disabled-microsoft-sqlserver-database-instances-sql-auditing-disabled.yaml`](../../pocs/2025/2025_mssql-audit-disabled-microsoft-sqlserver-database-instances-sql-auditing-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/mssql-audit-disabled.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/mssql/mssql-audit-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://learn.microsoft.com/en-us/sql/relational-databases/security/auditing/sql-server-audit-database-engine
- https://github.com/projectdiscovery/nuclei-templates
