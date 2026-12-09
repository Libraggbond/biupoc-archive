---
title: 'cache-event-notification-disabled: ElastiCache Event Notifications - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: cache event notification disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/elasticache/cache-event-notification-disabled.yaml
biupoc_url: https://poc.biu.life/ti/4JB7He9rqchNbuxAWtepaJjzeYiG5eza8UbBf_-9jozqtYNjSTOrIheHPji_zLOk1XKbdkvgWLZHTvggOuNR3ltzUNWLEiUB5NyJr8Yzrq_GOyo
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/elasticache/cache-event-notification-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/ElastiCacheSNS.html
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/ECEvents.SNS.html
- https://github.com/scrt/sitecore-nuclei-exploit/blob/main/.new-additions
---

# cache-event-notification-disabled: ElastiCache Event Notifications - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4JB7He9rqchNbuxAWtepaJjzeYiG5eza8UbBf_-9jozqtYNjSTOrIheHPji_zLOk1XKbdkvgWLZHTvggOuNR3ltzUNWLEiUB5NyJr8Yzrq_GOyo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：cache event notification disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon ElastiCache clusters are configured to send event notifications via Amazon Simple Notification Service (SNS) in order to monitor your cache clusters for important events and quickly mitigate any issues with your cache system.

## PoC

```yaml
id: cache-event-notification-disabled

info:
  name: ElastiCache Event Notifications - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that your Amazon ElastiCache clusters are configured to send event notifications via Amazon Simple Notification Service (SNS) in order to monitor your cache clusters for important events and quickly mitigate any issues with your cache system.
  impact: |
    Disabling ElastiCache event notifications prevents timely alerts about cluster events, such as failovers, maintenance updates, or configuration changes, which can hinder proactive incident response and monitoring.
  remediation: |
    To remediate the disabled ElastiCache event notifications, enable event notifications in the AWS Management Console by configuring an Amazon SNS topic to receive alerts for important cluster events.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/ElastiCache/enable-cluster-event-notifications.html
    - https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/ECEvents.SNS.html
  tags: cloud,devops,aws,amazon,elasticache,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let CacheClusterId of iterate(template.cacheclusterids)){
    set("cacheclusterid", CacheClusterId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws elasticache describe-cache-clusters --region $region --output json --query 'CacheClusters[*].CacheClusterId'

    extractors:
      - type: json
        name: cacheclusterids
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash

    source: |
        aws elasticache describe-cache-clusters --region $region --cache-cluster-id $cacheclusterid --query 'CacheClusters[*].NotificationConfiguration.TopicArn' --output json

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'replicationgroup + " ElastiCache Event Notifications is Disabled"'
# digest: 490a0046304402202b9deda0c6b4321d8571bf7d8b1a54f9aa019ef0612a7b4298e38d2f461e09f402205458f6f3f1d4e80a2b8c5902efc7b558675ec394a8148ab12e6ad378d8ce47aa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cache-event-notification-disabled-elasticache-event-notifications-disabled.yaml`](../../pocs/2025/2025_cache-event-notification-disabled-elasticache-event-notifications-disabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/elasticache/cache-event-notification-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/ElastiCacheSNS.html
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/ECEvents.SNS.html
- https://github.com/scrt/sitecore-nuclei-exploit/blob/main/.new-additions
