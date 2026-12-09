---
title: 'log-disconnections-disabled: PostgreSQL "log_disconnections" Parameter - Disabled'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/log-disconnections-disabled.yaml
biupoc_url: https://poc.biu.life/ti/G9IlF6muMyb4orTtns8avmfE50ZWSNv_vvIQdYrRYdm-DLhWWbXIQzjffRnv_XD5wkuFbhBru1G7GGk2UjqoPEtcPc6BLBssVIAu_sPicntRyAvcwfU
references:
- https://www.postgresql.org/docs/current/runtime-config-logging.html
- https://stackoverflow.com/questions/72436352/disable-disconnection-logging-on-postgressql
- https://cloud-kb.sentinelone.com/migration/log-disconnections-disabled
- https://docs.datadoghq.com/security/default_rules/def-000-w9z/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-RDS/enable-log-disconnections-for-postgresql.html
- https://dba.stackexchange.com/questions/283493/postgres-log-disconnections-on-does-not-log-disconnects
- https://postgresqlco.nf/doc/en/param/log_disconnections/
- https://www.azadvertizer.net/azpolicyadvertizer/eb6f77b9-bd53-4e35-a23d-7f65d5f0e446.html
- https://docs.kertos.io/en/article/verify-that-server-parameter-log-disconnections-is-set-to-on-for-postgresql-database-server
- https://avd.aquasec.com/misconfig/azure/postgresql-server/postgresql-flexible-server-log-disconnections-enabled/
---

# log-disconnections-disabled: PostgreSQL "log_disconnections" Parameter - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G9IlF6muMyb4orTtns8avmfE50ZWSNv_vvIQdYrRYdm-DLhWWbXIQzjffRnv_XD5wkuFbhBru1G7GGk2UjqoPEtcPc6BLBssVIAu_sPicntRyAvcwfU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The log_disconnections parameter in Alibaba Cloud RDS for PostgreSQL is disabled, meaning the database does not log session disconnections. This can hinder the ability to audit and analyze database connection activities effectively.

## PoC

```yaml
id: log-disconnections-disabled

info:
  name: PostgreSQL "log_disconnections" Parameter - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    The log_disconnections parameter in Alibaba Cloud RDS for PostgreSQL is disabled, meaning the database does not log session disconnections. This can hinder the ability to audit and analyze database connection activities effectively.
  reference:
    - https://www.alibabacloud.com/help/en/rds/apsaradb-rds-for-postgresql/use-a-parameter-template-to-configure-the-parameters-of-apsaradb-rds-for-postgresql-instances
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RDS/enable-log-disconnections-for-postgresql.html
  metadata:
    max-request: 1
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
      aliyun rds DescribeParameters --DBInstanceId $dbinstanceid --region $region | jq -r '.RunningParameters.DBInstanceParameter[] | select(.ParameterName == "log_disconnections") | {ParameterName, ParameterValue}'

    matchers:
      - type: word
        words:
          - '"ParameterValue": "off"'
          - '"ParameterName": "log_disconnections"'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'instance + " RDS log_disconnections Parameter for PostgreSQL Database Instances "'
# digest: 490a0046304402204e59b359a41fbd61fcff314b9f6c690ff24cd3dcfae57b0a9d6231bfb926f572022073e6ada8dae4a9d5c47cd0a64190ab068743738eed07939af2963d0dab4498f7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_log-disconnections-disabled-postgresql-log-disconnections-parameter-disabled.yaml`](../../pocs/2025/2025_log-disconnections-disabled-postgresql-log-disconnections-parameter-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/log-disconnections-disabled.yaml
- https://www.postgresql.org/docs/current/runtime-config-logging.html
- https://stackoverflow.com/questions/72436352/disable-disconnection-logging-on-postgressql
- https://cloud-kb.sentinelone.com/migration/log-disconnections-disabled
- https://docs.datadoghq.com/security/default_rules/def-000-w9z/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-RDS/enable-log-disconnections-for-postgresql.html
- https://dba.stackexchange.com/questions/283493/postgres-log-disconnections-on-does-not-log-disconnects
- https://postgresqlco.nf/doc/en/param/log_disconnections/
- https://www.azadvertizer.net/azpolicyadvertizer/eb6f77b9-bd53-4e35-a23d-7f65d5f0e446.html
- https://docs.kertos.io/en/article/verify-that-server-parameter-log-disconnections-is-set-to-on-for-postgresql-database-server
- https://avd.aquasec.com/misconfig/azure/postgresql-server/postgresql-flexible-server-log-disconnections-enabled/
