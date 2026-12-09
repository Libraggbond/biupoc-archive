---
title: 'cw-alarms-actions: CloudWatch Alarms Actions Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: CloudWatch Alarms Actions
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudwatch/cw-alarms-actions.yaml
biupoc_url: https://poc.biu.life/ti/a4jjgOUg8c-f3lNsCVObs0lj1HvtP4A90G_pIOQ9mfsABP91TxzaHgh1njQu6cG0W4ciLySfqGoAtRBOh659naYOllk
references:
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_EnableAlarmActions.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudWatch/cloudwatch-alarm-action-activated.html
- https://boto3.amazonaws.com/v1/documentation/api/1.35.24/guide/cw-example-using-alarms.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-319
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudWatch/cloudwatch-alarm-action.html
- https://www.clouddefense.ai/compliance-rules/fedramp-m-4/ac/cloudwatch-alarm-action-enabled
- https://docs.aws.amazon.com/sdk-for-go/v1/developer-guide/cw-example-using-alarm-actions.html
---

# cw-alarms-actions: CloudWatch Alarms Actions Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a4jjgOUg8c-f3lNsCVObs0lj1HvtP4A90G_pIOQ9mfsABP91TxzaHgh1njQu6cG0W4ciLySfqGoAtRBOh659naYOllk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：CloudWatch Alarms Actions
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all Amazon CloudWatch alarms have actions enabled (ActionEnabled: true) to respond to state changes.

## PoC

```yaml
id: cw-alarms-actions
info:
  name: CloudWatch Alarms Actions Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that all Amazon CloudWatch alarms have actions enabled (ActionEnabled: true) to respond to state changes.
  impact: |
    Without actions enabled, CloudWatch alarms cannot perform automated actions in response to state changes, potentially missing critical alerts.
  remediation: |
    Enable actions for each CloudWatch alarm by setting the ActionEnabled parameter to true, allowing for automated responses to alarms.
  reference:
    - https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,cloudwatch,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let AlarmName of iterate(template.alarms)){
    set("alarm", AlarmName)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws cloudwatch describe-alarms --region $region --query 'MetricAlarms[].AlarmName' --output json

    extractors:
      - type: json
        name: alarms
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
        aws cloudwatch describe-alarms --region $region --alarm-names "DiskWritesOpsAlarm" --query 'MetricAlarms[*].ActionsEnabled'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"The Amazon CloudWatch " + alarm + " does not have any active actions configured"'
# digest: 4a0a00473045022100ede2c7feac5d47c4f073d7d85d6334cc220a65dacf1cea096983d1a464343dbc022018c9b15d0dfb8bf7d39afcebf8b0731a790cd21ac2ff470fd5abf2b245ee30a5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cw-alarms-actions-cloudwatch-alarms-actions-enabled.yaml`](../../pocs/2025/2025_cw-alarms-actions-cloudwatch-alarms-actions-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudwatch/cw-alarms-actions.yaml
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_EnableAlarmActions.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudWatch/cloudwatch-alarm-action-activated.html
- https://boto3.amazonaws.com/v1/documentation/api/1.35.24/guide/cw-example-using-alarms.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-319
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudWatch/cloudwatch-alarm-action.html
- https://www.clouddefense.ai/compliance-rules/fedramp-m-4/ac/cloudwatch-alarm-action-enabled
- https://docs.aws.amazon.com/sdk-for-go/v1/developer-guide/cw-example-using-alarm-actions.html
