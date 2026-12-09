---
title: 'log-duration-disabled: PostgreSQL "log_duration" Parameter - Disabled'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/log-duration-disabled.yaml
biupoc_url: https://poc.biu.life/ti/OnhfR1bdRPsFVboq5P551qSVBIhyNU9zcLdXQ9kmdDotYNaCUjr4PEEy0ujag94-B4keWTR-I1r0J-cgEy3C99cDTDoZftJ_bpowEl7czJxmqA
references:
- https://cloud-kb.sentinelone.com/log-duration-disabled
- https://www.postgresql.org/docs/current/runtime-config-logging.html
- https://www.dbi-services.com/blog/the-log_duration-parameter-in-postgresql/
- https://www.azadvertizer.net/azpolicyadvertizer/eb6f77b9-bd53-4e35-a23d-7f65d5f0e8f3.html
- https://www.binadox.com/blog/binadox-article-log-duration/
- https://stackoverflow.com/questions/60067640/impact-of-log-duration-in-postgresql-performance
- https://www.percona.com/blog/detailed-logging-for-enterprise-grade-postgresql/
- https://luppeng.wordpress.com/2022/06/01/additional-storage-overhead-when-using-postgresql-log_duration-with-noisy-applications/
- https://orca.security/resources/blog/rds-postgresql-doesnt-have-duration-log/
- https://postgresqlco.nf/doc/en/param/log_duration/
---

# log-duration-disabled: PostgreSQL "log_duration" Parameter - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OnhfR1bdRPsFVboq5P551qSVBIhyNU9zcLdXQ9kmdDotYNaCUjr4PEEy0ujag94-B4keWTR-I1r0J-cgEy3C99cDTDoZftJ_bpowEl7czJxmqA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The log_duration parameter in PostgreSQL is disabled, meaning the database does not log the duration of SQL queries. This can make it difficult to monitor and analyze query performance or identify slow-running queries for optimization.

## PoC

```yaml
id: log-duration-disabled

info:
  name: PostgreSQL "log_duration" Parameter - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    The log_duration parameter in PostgreSQL is disabled, meaning the database does not log the duration of SQL queries. This can make it difficult to monitor and analyze query performance or identify slow-running queries for optimization.
  reference:
    - https://www.alibabacloud.com/help/en/rds/apsaradb-rds-for-postgresql/use-a-parameter-template-to-configure-the-parameters-of-apsaradb-rds-for-postgresql-instances
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RDS/enable-log-duration-for-postgresql.html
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
      aliyun rds DescribeParameters --DBInstanceId $dbinstanceid --region $region | jq -r '.RunningParameters.DBInstanceParameter[] | select(.ParameterName == "log_duration") | {ParameterName, ParameterValue}'

    matchers:
      - type: word
        words:
          - '"ParameterValue": "off"'
          - '"ParameterName": "log_duration"'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'instance + " RDS log_duration Parameter for PostgreSQL Database Instances "'
# digest: 4a0a00473045022100b06ccbd5514c7efc8fe339304a4b8eca3059658f4fd88bec14f522d88b368bed022041a7e867fd144c3a2d560fb2699b1792f4b46cb494a94e3f4b5f4181daf5b812:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_log-duration-disabled-postgresql-log-duration-parameter-disabled.yaml`](../../pocs/2025/2025_log-duration-disabled-postgresql-log-duration-parameter-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/log-duration-disabled.yaml
- https://cloud-kb.sentinelone.com/log-duration-disabled
- https://www.postgresql.org/docs/current/runtime-config-logging.html
- https://www.dbi-services.com/blog/the-log_duration-parameter-in-postgresql/
- https://www.azadvertizer.net/azpolicyadvertizer/eb6f77b9-bd53-4e35-a23d-7f65d5f0e8f3.html
- https://www.binadox.com/blog/binadox-article-log-duration/
- https://stackoverflow.com/questions/60067640/impact-of-log-duration-in-postgresql-performance
- https://www.percona.com/blog/detailed-logging-for-enterprise-grade-postgresql/
- https://luppeng.wordpress.com/2022/06/01/additional-storage-overhead-when-using-postgresql-log_duration-with-noisy-applications/
- https://orca.security/resources/blog/rds-postgresql-doesnt-have-duration-log/
- https://postgresqlco.nf/doc/en/param/log_duration/
