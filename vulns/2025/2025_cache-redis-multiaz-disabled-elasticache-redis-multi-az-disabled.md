---
title: 'cache-redis-multiaz-disabled: ElastiCache Redis Multi-AZ - Disabled'
cve: ''
severity: 中危
type: ''
vendor: redis
product: cache-redis-multiaz-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/elasticache/cache-redis-multiaz-disabled.yaml
biupoc_url: https://poc.biu.life/ti/5HWP1KROwQOrWMVxduDywdW5KBZ4Ii6-siVPv6EtGZ5kDbO8T-1CySSpbFv-jneFq_SihlJvV0MqpGZfTcqp09DJurEzDMKBHlndj02J
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aws/cache-redis-multiaz-disabled.yaml
- https://www.nops.io/disabled-multi-az-elasticache-redis-instances/
- https://orca.security/resources/blog/elasticache-redis-cluster-with-multi-az-disabled/
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/multi-az.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-aws-elasticache-redis-cluster-with-multi-az-automatic-failover-feature-set-to-enabled
- https://hub.prowler.com/check/elasticache_redis_cluster_multi_az_enabled
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
---

# cache-redis-multiaz-disabled: ElastiCache Redis Multi-AZ - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5HWP1KROwQOrWMVxduDywdW5KBZ4Ii6-siVPv6EtGZ5kDbO8T-1CySSpbFv-jneFq_SihlJvV0MqpGZfTcqp09DJurEzDMKBHlndj02J) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：cache-redis-multiaz-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon ElastiCache Redis cache clusters are using a Multi-AZ deployment configuration to enhance reliability through automatic failover.

## PoC

```yaml
id: cache-redis-multiaz-disabled

info:
  name: ElastiCache Redis Multi-AZ - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that your Amazon ElastiCache Redis cache clusters are using a Multi-AZ deployment configuration to enhance reliability through automatic failover.
  impact: |
    Disabling ElastiCache Redis Multi-AZ can lead to data loss and increased downtime in the event of a primary node failure, as failover to a secondary node in a different availability zone will not occur automatically.
  remediation: |
    Enable Multi-AZ replication in the ElastiCache Redis settings or create a new cluster with Multi-AZ enabled to ensure high availability.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/ElastiCache/elasticache-multi-az.html
    - https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/WhatIs.Components.html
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
        aws elasticache describe-replication-groups --region $region --replication-group-id $replicationgroup --query 'ReplicationGroups[*].MultiAZ'

    matchers:
      - type: word
        words:
          - 'disabled'

    extractors:
      - type: dsl
        dsl:
          - 'replicationgroup + " ElastiCache Redis Multi-AZ is Disabled"'
# digest: 490a004630440220427ed84b4f9fec905f6280bd6ce8366c3d91d8edd28a9ac79d32974a916da726022005c02d872966a4591fd1424386aaaa0f985e92a88dc9908525b86187d8769488:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cache-redis-multiaz-disabled-elasticache-redis-multi-az-disabled.yaml`](../../pocs/2025/2025_cache-redis-multiaz-disabled-elasticache-redis-multi-az-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/elasticache/cache-redis-multiaz-disabled.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aws/cache-redis-multiaz-disabled.yaml
- https://www.nops.io/disabled-multi-az-elasticache-redis-instances/
- https://orca.security/resources/blog/elasticache-redis-cluster-with-multi-az-disabled/
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/multi-az.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-aws-elasticache-redis-cluster-with-multi-az-automatic-failover-feature-set-to-enabled
- https://hub.prowler.com/check/elasticache_redis_cluster_multi_az_enabled
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
