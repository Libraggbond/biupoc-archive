---
title: 'rds-audit-disabled: RDS Database Instances - SQL Auditing Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RDS Database Instances
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/rds-audit-disabled.yaml
biupoc_url: https://poc.biu.life/ti/nBpucOHdm8fiqU1W5C9bgXsuU9-46CEUQK_kDjmSKvFWUVl0AvRSe3lt2YrM6lykssbcbOavkbIU5b6Q2RavOg1ymdIKxWpIvFCWlz0tekdwxvI
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://orca.security/resources/blog/rds-sql-auditing-is-disabled/
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Appendix.SQLServer.Options.Audit.Adding.html
- https://aws.amazon.com/blogs/database/how-to-enable-and-optimize-audits-on-amazon-rds-for-sql-server/
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Appendix.Oracle.CommonDBATasks.DisablingAuditing.html
- https://github.com/projectdiscovery/nuclei-templates
---

# rds-audit-disabled: RDS Database Instances - SQL Auditing Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nBpucOHdm8fiqU1W5C9bgXsuU9-46CEUQK_kDjmSKvFWUVl0AvRSe3lt2YrM6lykssbcbOavkbIU5b6Q2RavOg1ymdIKxWpIvFCWlz0tekdwxvI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RDS Database Instances
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SQL auditing is disabled on the RDS Database instances, meaning activities such as user queries and connection events are not logged. This may hinder the ability to track database activity, detect suspicious behavior, and comply with security auditing requirements.

## PoC

```yaml
id: rds-audit-disabled

info:
  name: RDS Database Instances - SQL Auditing Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    SQL auditing is disabled on the RDS Database instances, meaning activities such as user queries and connection events are not logged. This may hinder the ability to track database activity, detect suspicious behavior, and comply with security auditing requirements.
  reference:
    - https://www.alibabacloud.com/help/en/rds/apsaradb-rds-for-mysql/use-the-sql-explorer-and-audit-feature-on-an-apsaradb-rds-for-mysql-instance
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RDS/enable-audit-logs.html
  metadata:
    max-request: 2
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,alibaba-rds

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for(let DBInstanceId of iterate(template.dbinstanceid)){
    set("dbinstanceid", DBInstanceId)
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
      aliyun rds DescribeSQLCollectorPolicy --DBInstanceId $dbinstanceid --region $region

    matchers:
      - type: word
        words:
          - '"SQLCollectorStatus": "Disabled"'

    extractors:
      - type: dsl
        dsl:
          - 'dbinstanceid + " RDS Database Instances SQL Auditing Disabled "'
# digest: 490a00463044022028cdca0356b150bd29ac95327a5eb276331cde830eff7be2feec1c94f668f18902204652c90b1da9d39f6bc71d842c3e4ceaabbf28b4bf0c39a813baa1f523fa18cb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-audit-disabled-rds-database-instances-sql-auditing-disabled.yaml`](../../pocs/2025/2025_rds-audit-disabled-rds-database-instances-sql-auditing-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/rds-audit-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://orca.security/resources/blog/rds-sql-auditing-is-disabled/
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Appendix.SQLServer.Options.Audit.Adding.html
- https://aws.amazon.com/blogs/database/how-to-enable-and-optimize-audits-on-amazon-rds-for-sql-server/
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Appendix.Oracle.CommonDBATasks.DisablingAuditing.html
- https://github.com/projectdiscovery/nuclei-templates
