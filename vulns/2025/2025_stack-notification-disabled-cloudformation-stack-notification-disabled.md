---
title: 'stack-notification-disabled: CloudFormation Stack Notification - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: 未提取到有效的软件名称
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudformation/stack-notification-disabled.yaml
biupoc_url: https://poc.biu.life/ti/Hch7xiOo8iM33vHglxsg_z1uNDEeIvn0UIkrLJpjuRCtPLrjUXNnh6ddy-6N9-aFxsZewcmscJbj2S_xtZhEt30MqSwJR8J2pcNr2olI
references:
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/cloudformation/aws/stack_notifications_disabled/
- https://orca.security/resources/blog/aws-cloudformation-stack-notifications-are-disabled/
- https://docs.aws.amazon.com/systems-manager-automation-runbooks/latest/userguide/AWS-EnableCloudFormationStackSNSNotification.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/ensure-that-cloudformation-stacks-are-sending-event-notifications-to-an-sns-topic
- https://www.stream.security/rules/ensure-cloudformation-stacks-are-sending-event-notifications-to-an-sns-topic
- https://compliance.tf/docs/controls/aws/cloudformation_stack_notifications_enabled/
- https://docs.aws.amazon.com/config/latest/developerguide/cloudformation-stack-notification-check.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
---

# stack-notification-disabled: CloudFormation Stack Notification - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hch7xiOo8iM33vHglxsg_z1uNDEeIvn0UIkrLJpjuRCtPLrjUXNnh6ddy-6N9-aFxsZewcmscJbj2S_xtZhEt30MqSwJR8J2pcNr2olI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：未提取到有效的软件名称
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon CloudFormation stacks are using SNS topics to send notifications when important events occur.

## PoC

```yaml
id: stack-notification-disabled

info:
  name: CloudFormation Stack Notification - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that your Amazon CloudFormation stacks are using SNS topics to send notifications when important events occur.
  impact: |
    Disabling CloudFormation Stack Notifications can lead to reduced visibility into stack events and errors, delaying the detection of issues and hindering effective monitoring of changes and deployments in the cloud environment.
  remediation: |
    Enable CloudFormation Stack Notifications by configuring SNS (Simple Notification Service) topics for your CloudFormation stack. This will ensure real-time alerts on stack events, including updates, errors, and resource creation, providing better monitoring and visibility.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/CloudFormation/cloudformation-stack-notification.html
    - http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-stack.html
  tags: cloud,devops,aws,amazon,cloudformation,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let StackSummaries of iterate(template.stacksummaries)){
    set("stacksummary", StackSummaries)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws cloudformation list-stacks --region $region --stack-status-filter CREATE_COMPLETE --output json --query 'StackSummaries[*].StackName'

    extractors:
      - type: json
        name: stacksummaries
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
        aws cloudformation describe-stacks --region $region --stack-name $stacksummary --query 'Stacks[*].NotificationARNs[]'

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - '"CloudFormation Stack Notification " + stacksummary + " is Disabled"'
# digest: 4a0a00473045022100bc25a76faa0c7e58a4a92eb2f19a3274305669771d48c016d498e89c11662c5e02203a98e65faea988f9df8e4a27ba1c90ebfe9fb35920fbdaaaa0d8e8231552a475:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_stack-notification-disabled-cloudformation-stack-notification-disabled.yaml`](../../pocs/2025/2025_stack-notification-disabled-cloudformation-stack-notification-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudformation/stack-notification-disabled.yaml
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/cloudformation/aws/stack_notifications_disabled/
- https://orca.security/resources/blog/aws-cloudformation-stack-notifications-are-disabled/
- https://docs.aws.amazon.com/systems-manager-automation-runbooks/latest/userguide/AWS-EnableCloudFormationStackSNSNotification.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/ensure-that-cloudformation-stacks-are-sending-event-notifications-to-an-sns-topic
- https://www.stream.security/rules/ensure-cloudformation-stacks-are-sending-event-notifications-to-an-sns-topic
- https://compliance.tf/docs/controls/aws/cloudformation_stack_notifications_enabled/
- https://docs.aws.amazon.com/config/latest/developerguide/cloudformation-stack-notification-check.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
