---
title: 'rds-event-sub: RDS Security Group Event Notifications'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RDS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-event-sub.yaml
biupoc_url: https://poc.biu.life/ti/jsGe_QIvYlW3MutGXpGoNtP1GLo_2F24_VTylXCmloS8Wko3XP2arN-p5cad8J2WprgqjUpry3TjhmsKrEoC_oo9LdNu7vdCmQRl
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.overview.html
- https://orca.security/resources/blog/an-rds-event-subscription-for-critical-security-group-events-does-not-exist/
- https://github.com/hashicorp/policy-library-nist-policy-set-for-aws-terraform/blob/main/docs/policies/rds-security-group-event-notifications-configured-for-critical-events.md
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/notifications.html
- https://support.icompaas.com/support/solutions/articles/62000233737-ensure-rds-security-group-events-are-subscribed
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.Subscribing.html
- https://repost.aws/knowledge-center/create-rds-event-subscription
- https://www.pulumi.com/registry/packages/aws/api-docs/rds/eventsubscription/
- https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/db_event_subscription
---

# rds-event-sub: RDS Security Group Event Notifications

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jsGe_QIvYlW3MutGXpGoNtP1GLo_2F24_VTylXCmloS8Wko3XP2arN-p5cad8J2WprgqjUpry3TjhmsKrEoC_oo9LdNu7vdCmQRl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RDS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure RDS event notification subscriptions are active for database security group events to monitor and react to changes in security configurations.

## PoC

```yaml
id: rds-event-sub
info:
  name: RDS Security Group Event Notifications
  author: princechaddha
  severity: high
  description: |
    Ensure RDS event notification subscriptions are active for database security group events to monitor and react to changes in security configurations.
  impact: |
    Without notifications for security group events, unauthorized changes may go unnoticed, potentially leading to security breaches or data exposure.
  remediation: |
    Enable Amazon RDS event notification subscriptions for relevant database security group events through the AWS Management Console or AWS CLI.
  reference:
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.html
  tags: cloud,devops,aws,amazon,rds,aws-cloud-config

variables:
  region: "ap-northeast-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws rds describe-event-subscriptions --region $region --query "EventSubscriptionsList[?SourceType == 'db-security-group'].CustSubscriptionId"

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - '"There are no Amazon RDS event subscriptions created for database security groups available in " + region + " AWS region."'
# digest: 490a0046304402206dbf3f2479027e51894a7f8d6318a01a9ad7ee4ef8bf8887c796442a9bfa08b902201858d0922a1fead0ab9008d7f855f368757803f567c87f7475647200dcc91768:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-event-sub-rds-security-group-event-notifications.yaml`](../../pocs/2025/2025_rds-event-sub-rds-security-group-event-notifications.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-event-sub.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.overview.html
- https://orca.security/resources/blog/an-rds-event-subscription-for-critical-security-group-events-does-not-exist/
- https://github.com/hashicorp/policy-library-nist-policy-set-for-aws-terraform/blob/main/docs/policies/rds-security-group-event-notifications-configured-for-critical-events.md
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/notifications.html
- https://support.icompaas.com/support/solutions/articles/62000233737-ensure-rds-security-group-events-are-subscribed
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.Subscribing.html
- https://repost.aws/knowledge-center/create-rds-event-subscription
- https://www.pulumi.com/registry/packages/aws/api-docs/rds/eventsubscription/
- https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/db_event_subscription
