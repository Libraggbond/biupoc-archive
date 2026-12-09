---
title: 'rds-backtrack-disabled: AWS RDS Backtrack - Disabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: AWS RDS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-backtrack-disabled.yaml
biupoc_url: https://poc.biu.life/ti/oQTd4fr_Q0Q6TFlFA5uHiQc09lXkz1REWIZaRua4RSoQBJMY0GHf3QSwP-GLdbaUu-wij6GPMIopA1x6yHYu
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Managing.Backtrack.Disabling.html
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Managing.Backtrack.Configuring.html
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Managing.Backtrack.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/backtrack.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-326
- https://support.icompaas.com/support/solutions/articles/62000233745-check-if-rds-aurora-mysql-clusters-have-backtrack-enabled
- https://aws.amazon.com/blogs/aws/amazon-aurora-backtrack-turn-back-time/
- https://repost.aws/questions/QUlDNdt_WfTDqUwqSOOau-Ng/rds-backtracking
---

# rds-backtrack-disabled: AWS RDS Backtrack - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oQTd4fr_Q0Q6TFlFA5uHiQc09lXkz1REWIZaRua4RSoQBJMY0GHf3QSwP-GLdbaUu-wij6GPMIopA1x6yHYu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：AWS RDS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Backtrack feature is enabled for your Amazon Aurora (with MySQL compatibility) database clusters in order to backtrack your clusters to a specific time, without using backups.

## PoC

```yaml
id: rds-backtrack-disabled

info:
  name: AWS RDS Backtrack - Disabled
  author: DhiyaneshDK
  severity: low
  description: |
    Ensure that the Backtrack feature is enabled for your Amazon Aurora (with MySQL compatibility) database clusters in order to backtrack your clusters to a specific time, without using backups.
  impact: |
    Unable to quickly revert the database to a previous state, leading to longer recovery times in case of accidental changes or data corruption.
  remediation: |
    Enable Backtrack for the RDS instance through the AWS Management Console, CLI, or API, and configure the desired backtrack window to allow quick recovery.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/RDS/backtrack.html
    - https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Managing.Backtrack.html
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
      aws rds describe-db-clusters --region $region --output json --query 'DBClusters[?Engine==`aurora-mysql`].DBClusterIdentifier | []'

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
        aws rds describe-db-clusters --region $region --db-cluster-identifier $dbcluster --query 'DBClusters[*].BacktrackWindow' --output json

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'dbcluster + " AWS RDS Backtrack is Disabled"'
# digest: 4a0a00473045022100cd16d9b7260f34a59060612c8c33b53463ae33022ce24b9a1b019d3e3c50f15b0220793fd5d67b01a6c17952e4eb20a97e8d947cbe9a04dedded9e201000deeca2a0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-backtrack-disabled-aws-rds-backtrack-disabled.yaml`](../../pocs/2025/2025_rds-backtrack-disabled-aws-rds-backtrack-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-backtrack-disabled.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Managing.Backtrack.Disabling.html
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Managing.Backtrack.Configuring.html
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Managing.Backtrack.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/backtrack.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-326
- https://support.icompaas.com/support/solutions/articles/62000233745-check-if-rds-aurora-mysql-clusters-have-backtrack-enabled
- https://aws.amazon.com/blogs/aws/amazon-aurora-backtrack-turn-back-time/
- https://repost.aws/questions/QUlDNdt_WfTDqUwqSOOau-Ng/rds-backtracking
