---
title: 'mysql-audit-disabled: MySQL Database Instances - SQL Auditing Disabled'
cve: ''
severity: 高危
type: ''
vendor: oracle
product: MySQL Database Instances
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/mysql-audit-disabled.yaml
biupoc_url: https://poc.biu.life/ti/iY5jhblLR8FXht8Uw6cz3h20V6hMeVLP7aZwMC8X0KzcQPF2zk4bl_T0lx4X94T6jgUroBXiXAhLGlzrOHvnfyJGHcv8qLYpNcS56p98MQXnJl0cuQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/mysql-audit-disabled.yaml
- https://dev.mysql.com/doc/refman/9.3/en/audit-log-disabling.html
- https://docs.cloud.google.com/sql/docs/mysql/use-db-audit
- https://github.com/dhiyaneshdk
---

# mysql-audit-disabled: MySQL Database Instances - SQL Auditing Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iY5jhblLR8FXht8Uw6cz3h20V6hMeVLP7aZwMC8X0KzcQPF2zk4bl_T0lx4X94T6jgUroBXiXAhLGlzrOHvnfyJGHcv8qLYpNcS56p98MQXnJl0cuQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：MySQL Database Instances
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SQL auditing is disabled on the MySQL database instances, meaning activities such as user queries and connection events are not logged. This may hinder the ability to track database activity, detect suspicious behavior, and comply with security auditing requirements.

## PoC

```yaml
id: mysql-audit-disabled

info:
  name: MySQL Database Instances - SQL Auditing Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    SQL auditing is disabled on the MySQL database instances, meaning activities such as user queries and connection events are not logged. This may hinder the ability to track database activity, detect suspicious behavior, and comply with security auditing requirements.
  reference:
    - https://www.alibabacloud.com/help/en/rds/apsaradb-rds-for-mysql/use-the-sql-explorer-and-audit-feature-on-an-apsaradb-rds-for-mysql-instance
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RDS/enable-mysql-audit-logs.html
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
      aliyun rds DescribeDBInstances --Engine MySQL --region $region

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
          - 'instance + " MySQL Database Instances SQL Auditing Disabled "'
# digest: 490a0046304402205a1185f2c0c30f07ffd9e058302d352539f591ef9f9b70d138ed10ff3214bf11022036b2bfdece214484a0fea82769f3b63f634ee1118a3681191aed816759316068:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mysql-audit-disabled-mysql-database-instances-sql-auditing-disabled.yaml`](../../pocs/2025/2025_mysql-audit-disabled-mysql-database-instances-sql-auditing-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/mysql-audit-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/mysql-audit-disabled.yaml
- https://dev.mysql.com/doc/refman/9.3/en/audit-log-disabling.html
- https://docs.cloud.google.com/sql/docs/mysql/use-db-audit
- https://github.com/dhiyaneshdk
