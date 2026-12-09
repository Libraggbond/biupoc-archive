---
title: 'rds-cluster-protection-disabled: RDS Cluster Deletion Protection - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: RDS Cluster
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-cluster-protection-disabled.yaml
biupoc_url: https://poc.biu.life/ti/lSy71a5fko4MuxSu9QV3m7E9BntMc93LnZgYK7dQEAvIvOx2ifqIdq6hyoiFwE3njwZj14MCqah7mVdFt-1_LRmTmIxVgskjOpenrdYse6eu
references:
- https://docs.aws.amazon.com/config/latest/developerguide/rds-cluster-deletion-protection-enabled.html
- https://www.elastic.co/guide/en/security/8.19/aws-rds-db-instance-or-cluster-deletion-protection-disabled.html
- https://repost.aws/questions/QU2o4hJ6ZFQ0qFzlHgAS5DXg/how-to-disable-deletion-protection
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-that-rds-clusters-and-instances-have-deletion-protection-enabled
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_DeleteCluster.html
- https://docs.alphasoc.com/detections_and_findings/alphasoc_detections/aws_rds_deletion_protection_disabled/
- https://stackoverflow.com/questions/77891765/cant-delete-aws-rds-global-database-deletion-protection-option-missing
- https://docs.datadoghq.com/security/default_rules/def-000-7x0/
- https://avd.aquasec.com/misconfig/aws/rds/aws-0343/
- https://aws.amazon.com/about-aws/whats-new/2018/09/amazon-rds-now-provides-database-deletion-protection/
---

# rds-cluster-protection-disabled: RDS Cluster Deletion Protection - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lSy71a5fko4MuxSu9QV3m7E9BntMc93LnZgYK7dQEAvIvOx2ifqIdq6hyoiFwE3njwZj14MCqah7mVdFt-1_LRmTmIxVgskjOpenrdYse6eu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：RDS Cluster
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all your provisioned Amazon Aurora database clusters are protected from accidental deletion by having the Deletion Protection feature enabled at the Aurora cluster level.

## PoC

```yaml
id: rds-cluster-protection-disabled

info:
  name: RDS Cluster Deletion Protection - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that all your provisioned Amazon Aurora database clusters are protected from accidental deletion by having the Deletion Protection feature enabled at the Aurora cluster level.
  impact: |
    The RDS cluster can be accidentally deleted, leading to potential data loss and service disruption.
  remediation: |
    Enable deletion protection for the RDS cluster via the AWS Management Console, CLI, or API to prevent accidental deletion.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/RDS/cluster-deletion-protection.html
    - https://aws.amazon.com/about-aws/whats-new/2018/09/amazon-rds-now-provides-database-deletion-protection/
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
        aws rds describe-db-clusters --region $region --db-cluster-identifier $dbcluster --query 'DBClusters[*].DeletionProtection' --output json

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - 'dbcluster + " RDS Cluster Deletion Protection is Disabled"'
# digest: 4b0a00483046022100c62fec7142f96c5fcee64e79b191c1c3346f1e0dd8fe04592e3f68200e30f323022100a01043e1f50b527f87dac2846470e04751af42ecbadff2d4f17003377d01b827:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-cluster-protection-disabled-rds-cluster-deletion-protection-disabled.yaml`](../../pocs/2025/2025_rds-cluster-protection-disabled-rds-cluster-deletion-protection-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-cluster-protection-disabled.yaml
- https://docs.aws.amazon.com/config/latest/developerguide/rds-cluster-deletion-protection-enabled.html
- https://www.elastic.co/guide/en/security/8.19/aws-rds-db-instance-or-cluster-deletion-protection-disabled.html
- https://repost.aws/questions/QU2o4hJ6ZFQ0qFzlHgAS5DXg/how-to-disable-deletion-protection
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-that-rds-clusters-and-instances-have-deletion-protection-enabled
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_DeleteCluster.html
- https://docs.alphasoc.com/detections_and_findings/alphasoc_detections/aws_rds_deletion_protection_disabled/
- https://stackoverflow.com/questions/77891765/cant-delete-aws-rds-global-database-deletion-protection-option-missing
- https://docs.datadoghq.com/security/default_rules/def-000-7x0/
- https://avd.aquasec.com/misconfig/aws/rds/aws-0343/
- https://aws.amazon.com/about-aws/whats-new/2018/09/amazon-rds-now-provides-database-deletion-protection/
