---
title: 'rds-event-sub-enable: RDS Event Subscription Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RDS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-event-sub-enable.yaml
biupoc_url: https://poc.biu.life/ti/kE6wlTvTl6CfjYvOHcb0OUTVhAqgVE5lE6R1js55fha6RQ_dCZgLUkdEEZRzW-kKmEbyX4cUeP3LTdQzDWA6jBNV21Y6HfkIYQx_
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.Subscribing.html
- https://stackoverflow.com/questions/72991928/aws-rds-event-subscriptions-not-triggered
- https://github.com/prowler-cloud/prowler/issues/4927
- https://repost.aws/questions/QUfQTG6786SMumBoxtw2XvmA/question-about-rds-event-subscription
- https://oneuptime.com/blog/post/2026-02-12-enable-rds-event-notifications-via-sns/view
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/notifications.html
- https://orca.security/resources/blog/an-rds-event-subscription-for-critical-security-group-events-does-not-exist/
- https://support.icompaas.com/support/solutions/articles/62000233737-ensure-rds-security-group-events-are-subscribed
- https://serverlessland.com/patterns/rds-sns-event-notification
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.Messages.html
---

# rds-event-sub-enable: RDS Event Subscription Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kE6wlTvTl6CfjYvOHcb0OUTVhAqgVE5lE6R1js55fha6RQ_dCZgLUkdEEZRzW-kKmEbyX4cUeP3LTdQzDWA6jBNV21Y6HfkIYQx_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RDS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures Amazon RDS event notifications are enabled for database instance level events, allowing for real-time alerts on operational changes.

## PoC

```yaml
id: rds-event-sub-enable
info:
  name: RDS Event Subscription Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensures Amazon RDS event notifications are enabled for database instance level events, allowing for real-time alerts on operational changes.
  impact: |
    Lack of event notifications may delay the response to critical RDS operational events, affecting database availability and performance.
  remediation: |
    Enable RDS event notification subscriptions for relevant database instance level events through the AWS Management Console or AWS CLI.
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
      aws rds describe-event-subscriptions --region $region --query "EventSubscriptionsList[?SourceType == 'db-instance'].CustSubscriptionId"

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - '"There are no Amazon RDS event subscriptions created for instance level events in " + region + " AWS region"'
# digest: 4b0a00483046022100c570b20803b135e2f2c84679a1ce3f4afdebdbabf27e1788effe477f81776e76022100f64c818db336c2f0c33e20601c43e315aaa6714a6922f524bfb5be36dd038d6a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-event-sub-enable-rds-event-subscription-not-enabled.yaml`](../../pocs/2025/2025_rds-event-sub-enable-rds-event-subscription-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-event-sub-enable.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.Subscribing.html
- https://stackoverflow.com/questions/72991928/aws-rds-event-subscriptions-not-triggered
- https://github.com/prowler-cloud/prowler/issues/4927
- https://repost.aws/questions/QUfQTG6786SMumBoxtw2XvmA/question-about-rds-event-subscription
- https://oneuptime.com/blog/post/2026-02-12-enable-rds-event-notifications-via-sns/view
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/notifications.html
- https://orca.security/resources/blog/an-rds-event-subscription-for-critical-security-group-events-does-not-exist/
- https://support.icompaas.com/support/solutions/articles/62000233737-ensure-rds-security-group-events-are-subscribed
- https://serverlessland.com/patterns/rds-sns-event-notification
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.Messages.html
