---
title: 'rds-event-notify: RDS Event Notification Absence'
cve: ''
severity: 中危
type: ''
vendor: ''
product: rds-event-notify
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-event-notify.yaml
biupoc_url: https://poc.biu.life/ti/vMiVrJ1mZ1wUOpRCfw6NEtktFx1EutPwqHWM5K0M1c80lY3pNMWRMLDbiBcRwjG7JMDUyESa9y3Ty3D-Mqngxl4n_g
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.overview.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/notifications.html
- https://repost.aws/questions/QUPHWoIkxpT6mIuBWHwWmXhQ/rds-event-notifications-subsciptions-some-messages-with-no-eventid
- https://dzone.com/articles/how-can-i-know-what-happens-inside-amazon-rds
- https://serverlessland.com/patterns/rds-sns-event-notification
- https://aws.amazon.com/blogs/database/customize-amazon-rds-events-notification-using-amazon-eventbridge-and-aws-lambda/
- https://repost.aws/knowledge-center/create-rds-event-subscription
- https://github.com/prowler-cloud/prowler/issues/4927
- https://stackoverflow.com/questions/71343258/why-are-aws-rds-events-notifications-not-received-while-using-encrypted-sns-topi
---

# rds-event-notify: RDS Event Notification Absence

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vMiVrJ1mZ1wUOpRCfw6NEtktFx1EutPwqHWM5K0M1c80lY3pNMWRMLDbiBcRwjG7JMDUyESa9y3Ty3D-Mqngxl4n_g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：rds-event-notify
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for the activation of event notifications for Amazon RDS instances to monitor significant database events.

## PoC

```yaml
id: rds-event-notify
info:
  name: RDS Event Notification Absence
  author: princechaddha
  severity: medium
  description: |
    Checks for the activation of event notifications for Amazon RDS instances to monitor significant database events.
  impact: |
    Without event notifications, there's a risk of missing critical database events, impacting operational awareness and incident response.
  remediation: |
    Enable event notifications in Amazon RDS by creating an event subscription with Amazon SNS to receive notifications.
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
      aws rds describe-event-subscriptions --region $region --query 'EventSubscriptionsList'

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - '"No event notifications for RDS resources in " + region + " AWS region"'
# digest: 4a0a00473045022100c353a0f7695375fad5268b3bf767c0d48ea8b7ebff5d02c162d141355464781e02201dbe78f729940729cc1625b7c25d8a3729630f7ebe050886dbcda9fb392e7b4e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-event-notify-rds-event-notification-absence.yaml`](../../pocs/2025/2025_rds-event-notify-rds-event-notification-absence.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-event-notify.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.overview.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/notifications.html
- https://repost.aws/questions/QUPHWoIkxpT6mIuBWHwWmXhQ/rds-event-notifications-subsciptions-some-messages-with-no-eventid
- https://dzone.com/articles/how-can-i-know-what-happens-inside-amazon-rds
- https://serverlessland.com/patterns/rds-sns-event-notification
- https://aws.amazon.com/blogs/database/customize-amazon-rds-events-notification-using-amazon-eventbridge-and-aws-lambda/
- https://repost.aws/knowledge-center/create-rds-event-subscription
- https://github.com/prowler-cloud/prowler/issues/4927
- https://stackoverflow.com/questions/71343258/why-are-aws-rds-events-notifications-not-received-while-using-encrypted-sns-topi
