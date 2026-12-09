---
title: 'cache-automatic-backups-disabled: ElastiCache Automatic Backups - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ElastiCache Automatic Backups
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/elasticache/cache-automatic-backups-disabled.yaml
biupoc_url: https://poc.biu.life/ti/g1dftsAYkyQYnP4RCaA3TsuX2UZM_FmkNsCMQmZ589Jef5p-4N2sWgeOhFotCu2wnkni7jyf_fw6Tre-S2I5AYGLiioJB_gZwA26PvgVqN4c
references:
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups-automatic.html
- https://docs.aws.amazon.com/config/latest/developerguide/elasticache-automatic-backup-check-enabled.html
- https://www.binadox.com/blog/binadox-article-enable-automatic-backups/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-that-amazon-elasticache-redis-clusters-have-automatic-backup-turned-on
- https://docs.aws.amazon.com/config/latest/developerguide/elasticache-redis-cluster-automatic-backup-check.html
- https://joudwawad.medium.com/aws-elasticache-deep-dive-8012d0220475
- https://oneuptime.com/blog/post/2026-02-12-set-up-elasticache-redis-backups/view
- https://support.icompaas.com/support/solutions/articles/62000223560-ensure-elasticache-redis-cluster-automatic-backup-enabled
- https://docs.datadoghq.com/security/default_rules/def-000-fyu/
- https://aquasecurity.github.io/tfsec/v0.63.1/checks/aws/elasticache/enable-backup-retention/
---

# cache-automatic-backups-disabled: ElastiCache Automatic Backups - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g1dftsAYkyQYnP4RCaA3TsuX2UZM_FmkNsCMQmZ589Jef5p-4N2sWgeOhFotCu2wnkni7jyf_fw6Tre-S2I5AYGLiioJB_gZwA26PvgVqN4c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ElastiCache Automatic Backups
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Amazon ElastiCache is configured to take automatic daily backups for Redis cache clusters.

## PoC

```yaml
id: cache-automatic-backups-disabled

info:
  name: ElastiCache Automatic Backups - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that Amazon ElastiCache is configured to take automatic daily backups for Redis cache clusters.
  impact: |
    Disabling ElastiCache automatic backups increases the risk of data loss, as you won't have point-in-time recovery options in case of data corruption or accidental deletion.
  remediation: |
    enable automatic backups in the AWS Management Console for your ElastiCache Redis or Memcached cluster to ensure regular snapshots for data recovery.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/ElastiCache/enable-automatic-backups.html
    - https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/backups-automatic.html
  tags: cloud,devops,aws,amazon,elasticache,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let ReplicationGroupId of iterate(template.replicationgroupids)){
    set("replicationgroup", ReplicationGroupId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws elasticache describe-replication-groups --region $region --output json --query 'ReplicationGroups[*].ReplicationGroupId'

    extractors:
      - type: json
        name: replicationgroupids
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash

    source: |
        aws elasticache describe-replication-groups --replication-group-id $replicationgroup --query 'ReplicationGroups[*].SnapshotRetentionLimit' --region $region --output json

    matchers:
      - type: word
        words:
          - '0'

    extractors:
      - type: dsl
        dsl:
          - 'replicationgroup + " ElastiCache Automatic Backups is Disabled"'
# digest: 4a0a004730450221008465cb9d9adcf0af92d01705b4b1b96bb99e2d102c68031c3859cb59ba888f2602204d39d2985713c96993171906ce192e6266837bab101439560d3da3bc0f3a39ab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cache-automatic-backups-disabled-elasticache-automatic-backups-disabled.yaml`](../../pocs/2025/2025_cache-automatic-backups-disabled-elasticache-automatic-backups-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/elasticache/cache-automatic-backups-disabled.yaml
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups-automatic.html
- https://docs.aws.amazon.com/config/latest/developerguide/elasticache-automatic-backup-check-enabled.html
- https://www.binadox.com/blog/binadox-article-enable-automatic-backups/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-that-amazon-elasticache-redis-clusters-have-automatic-backup-turned-on
- https://docs.aws.amazon.com/config/latest/developerguide/elasticache-redis-cluster-automatic-backup-check.html
- https://joudwawad.medium.com/aws-elasticache-deep-dive-8012d0220475
- https://oneuptime.com/blog/post/2026-02-12-set-up-elasticache-redis-backups/view
- https://support.icompaas.com/support/solutions/articles/62000223560-ensure-elasticache-redis-cluster-automatic-backup-enabled
- https://docs.datadoghq.com/security/default_rules/def-000-fyu/
- https://aquasecurity.github.io/tfsec/v0.63.1/checks/aws/elasticache/enable-backup-retention/
