---
title: 'cw-alarm-action-set: CloudWatch Alarm Action Not Set'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudWatch
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudwatch/cw-alarm-action-set.yaml
biupoc_url: https://poc.biu.life/ti/sWNuf0nq3rSTO6qCTP-E84jG8oGqcGC-i1Aw2jG0-HcpWKbghMTMONsXuYWCmuilUDI60A6ILRfXu_TYhmzGkKF0a1hp6A
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudwatch/cw-alarm-action-set.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudWatch/cloudwatch-alarm-action.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-actions.html
- https://repost.aws/questions/QUjkRdhHGCTIWVTaVM5qBF9Q/cloudwatch-alarm-not-invoking-action
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-319
- https://github.com/projectdiscovery/nuclei-templates
- https://boto3.amazonaws.com/v1/documentation/api/1.35.24/guide/cw-example-using-alarms.html
---

# cw-alarm-action-set: CloudWatch Alarm Action Not Set

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sWNuf0nq3rSTO6qCTP-E84jG8oGqcGC-i1Aw2jG0-HcpWKbghMTMONsXuYWCmuilUDI60A6ILRfXu_TYhmzGkKF0a1hp6A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudWatch
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon CloudWatch alarms have actions configured for the ALARM state to automate response to incidents.

## PoC

```yaml
id: cw-alarm-action-set
info:
  name: CloudWatch Alarm Action Not Set
  author: princechaddha
  severity: medium
  description: |
    Ensure Amazon CloudWatch alarms have actions configured for the ALARM state to automate response to incidents.
  impact: |
    Without actions, CloudWatch alarms may not trigger automated incident response or notifications, potentially delaying mitigation.
  remediation: |
    Configure at least one action for each CloudWatch alarm to ensure timely response to monitored issues.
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
         aws cloudwatch describe-alarms --region $region --alarm-names "$alarm" --query 'MetricAlarms[*].AlarmActions[]' --output json

    matchers:
      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - '"The Amazon CloudWatch " + alarm +" is not configured with any actions for the ALARM state."'
# digest: 4a0a00473045022100ec74e58a4ecafde302484c27c761d114bc2c7babcae0491458a94cf6a12acb6d02206af1f79eb9666f2fbd805e82bd2ceb14b75a51fcde66b1105180ff55021ab68a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cw-alarm-action-set-cloudwatch-alarm-action-not-set.yaml`](../../pocs/2025/2025_cw-alarm-action-set-cloudwatch-alarm-action-not-set.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudwatch/cw-alarm-action-set.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudWatch/cloudwatch-alarm-action.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-actions.html
- https://repost.aws/questions/QUjkRdhHGCTIWVTaVM5qBF9Q/cloudwatch-alarm-not-invoking-action
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-319
- https://github.com/projectdiscovery/nuclei-templates
- https://boto3.amazonaws.com/v1/documentation/api/1.35.24/guide/cw-example-using-alarms.html
