---
title: 'cache-redis-encryption-disabled: ElastiCache Redis In-Transit and At-Rest Encryption - Disabled'
cve: ''
severity: 高危
type: ''
vendor: redis
product: ElastiCache Redis
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/elasticache/cache-redis-encryption-disabled.yaml
biupoc_url: https://poc.biu.life/ti/zf02JT4CIxtZ8Ld-OAeYnEESy4wDj4v8k2HgSo9eXwzy1ivKwHNSblxFATXo94YItTI_oPQUaTMEbhWfQrDKtU5knMuhMvwzc_WzdkV7OXzxS_deqVaSIdz_0dWLKjkfdSODVmc
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/ElastiCache/in-transit-and-at-rest-encryption.html
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/in-transit-encryption.html
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/in-transit-encryption-enable.html
- https://sourcery.ai/vulnerabilities/aws-elasticache-encryption-disabled
- https://oneuptime.com/blog/post/2026-02-12-enable-elasticache-redis-encryption/view
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/at-rest-encryption.html
- https://stackoverflow.com/questions/78799246/why-is-encryption-data-at-rest-and-encryption-in-transit-data-must-be-disabled-w
---

# cache-redis-encryption-disabled: ElastiCache Redis In-Transit and At-Rest Encryption - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zf02JT4CIxtZ8Ld-OAeYnEESy4wDj4v8k2HgSo9eXwzy1ivKwHNSblxFATXo94YItTI_oPQUaTMEbhWfQrDKtU5knMuhMvwzc_WzdkV7OXzxS_deqVaSIdz_0dWLKjkfdSODVmc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ElastiCache Redis
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon ElastiCache Redis cache clusters are encrypted in order to meet security and compliance requirements.

## PoC

```yaml
id: cache-redis-encryption-disabled

info:
  name: ElastiCache Redis In-Transit and At-Rest Encryption - Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    Ensure that your Amazon ElastiCache Redis cache clusters are encrypted in order to meet security and compliance requirements.
  impact: |
    Sensitive data transmitted or stored in Redis could be exposed, leading to potential data breaches or unauthorized access.
  remediation: |
    Enable in-transit and at-rest encryption in the Redis cluster settings to protect sensitive data.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/ElastiCache/in-transit-and-at-rest-encryption.html
    - https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/in-transit-encryption.html
    - https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/at-rest-encryption.html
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
        aws elasticache describe-replication-groups --region $region --replication-group-id $replicationgroup --query 'ReplicationGroups[*].[AtRestEncryptionEnabled,TransitEncryptionEnabled] | []' --output json

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - 'replicationgroup + " ElastiCache Redis In-Transit and At-Rest Encryption is Disabled"'
# digest: 4a0a0047304502201dd38f5bc616ffe3628f6f6f53827636fcff6ffaf03b2a7b9207c88376dc79e2022100f11960c7516037443a67fc2ee43e99baf683b701c9a2b3b22bb0e89467529b74:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cache-redis-encryption-disabled-elasticache-redis-in-transit-and-at-rest-encryption-disabl.yaml`](../../pocs/2025/2025_cache-redis-encryption-disabled-elasticache-redis-in-transit-and-at-rest-encryption-disabl.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/elasticache/cache-redis-encryption-disabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/ElastiCache/in-transit-and-at-rest-encryption.html
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/in-transit-encryption.html
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/in-transit-encryption-enable.html
- https://sourcery.ai/vulnerabilities/aws-elasticache-encryption-disabled
- https://oneuptime.com/blog/post/2026-02-12-enable-elasticache-redis-encryption/view
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/at-rest-encryption.html
- https://stackoverflow.com/questions/78799246/why-is-encryption-data-at-rest-and-encryption-in-transit-data-must-be-disabled-w
