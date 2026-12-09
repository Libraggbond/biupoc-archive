---
title: 'rds-insights-disabled: RDS Performance Insights - Disabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: RDS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-insights-disabled.yaml
biupoc_url: https://poc.biu.life/ti/8BVudUVk5tw7yEl68Y4M_DzKSIdCRl9_jmtfAtKN54JOgnzjRUgXcYdhpnmCY2xUYZpSHXb4izjyMlwCBxtIIHvxybBt4z2L
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.Enabling.html
- https://docs.aws.amazon.com/documentdb/latest/developerguide/performance-insights-enabling.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/bc-aws-353
- https://www.digitalxc.com/use_cases/aws-rds-disable-sql-server-performance-insights/
- https://stackoverflow.com/questions/74644458/how-do-i-disable-rds-performance-insights-for-a-t4g-mysql-instance
- https://dba.stackexchange.com/questions/339800/unable-to-enable-performance-insights-on-amazon-rds-db-t3-small-instance
- https://repost.aws/questions/QUmFNPxYZVR36IR_zMA0H_xA/turning-on-performance-insights-for-rds-mysql-instance
- https://aws.amazon.com/rds/performance-insights/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-insights-disabled.yaml
- https://www.reddit.com/r/aws/comments/qs5afk/how_to_disable_performance_insights_on_rds/
---

# rds-insights-disabled: RDS Performance Insights - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8BVudUVk5tw7yEl68Y4M_DzKSIdCRl9_jmtfAtKN54JOgnzjRUgXcYdhpnmCY2xUYZpSHXb4izjyMlwCBxtIIHvxybBt4z2L) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：RDS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon RDS MySQL and PostgreSQL database instances have the Performance Insights feature enabled in order to allow you to obtain a better overview of your databases performance as well as help you to identify potential performance issues.

## PoC

```yaml
id: rds-insights-disabled

info:
  name: RDS Performance Insights - Disabled
  author: DhiyaneshDK
  severity: low
  description: |
    Ensure that your Amazon RDS MySQL and PostgreSQL database instances have the Performance Insights feature enabled in order to allow you to obtain a better overview of your databases performance as well as help you to identify potential performance issues.
  impact: |
    Inability to monitor and analyze database performance metrics, making it harder to identify and resolve performance bottlenecks.
  remediation: |
    Enable Performance Insights for the RDS instance in the AWS Management Console or via CLI/API to monitor and analyze database performance metrics.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/RDS/performance-insights.html
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.Enabling.html
  tags: cloud,devops,aws,amazon,rds,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let DBClusterIdentifier of iterate(template.dbclusters)){
    set("dbcluster", DBClusterIdentifier)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws rds describe-db-instances --region $region --output json --query 'DBInstances[?Engine==`mysql` || Engine==`aurora-mysql` || Engine==`aurora-postgresql` || Engine==`postgres`].DBInstanceIdentifier | []'

    extractors:
      - type: json
        name: dbclusters
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash

    source: |
        aws rds describe-db-instances --region $region --db-instance-identifier $dbcluster --query 'DBInstances[*].PerformanceInsightsEnabled' --output json

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - 'dbcluster + " RDS Performance Insights is Disabled"'
# digest: 490a004630440220271bbc7c6334b1ed995fd003f44a076b6c4ab2985835f540fa9ebfc7b1cd3e3e022069e7636b2fdce42a8ee59733a8d3b7760768487c709ba2d7117afc3f271e9ea9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-insights-disabled-rds-performance-insights-disabled.yaml`](../../pocs/2025/2025_rds-insights-disabled-rds-performance-insights-disabled.yaml)


## 参考链接

- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.Enabling.html
- https://docs.aws.amazon.com/documentdb/latest/developerguide/performance-insights-enabling.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/bc-aws-353
- https://www.digitalxc.com/use_cases/aws-rds-disable-sql-server-performance-insights/
- https://stackoverflow.com/questions/74644458/how-do-i-disable-rds-performance-insights-for-a-t4g-mysql-instance
- https://dba.stackexchange.com/questions/339800/unable-to-enable-performance-insights-on-amazon-rds-db-t3-small-instance
- https://repost.aws/questions/QUmFNPxYZVR36IR_zMA0H_xA/turning-on-performance-insights-for-rds-mysql-instance
- https://aws.amazon.com/rds/performance-insights/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-insights-disabled.yaml
- https://www.reddit.com/r/aws/comments/qs5afk/how_to_disable_performance_insights_on_rds/
