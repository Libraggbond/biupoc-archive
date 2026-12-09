---
title: 'cloudtrail-integrated-cloudwatch: CloudTrail CloudWatch Integration'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudTrail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-integrated-cloudwatch.yaml
biupoc_url: https://poc.biu.life/ti/9UnVjggFsugLN_wqA0WBQzXAbTuSfx-gqZUpbttjvBRKwMZ5An4UhcpgRPkWSSgrGSS7Ji-wcLA87M-Go2bPywb0SAiMi4FvYg
references:
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/send-cloudtrail-events-to-cloudwatch-logs.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/monitor-cloudtrail-log-files-with-cloudwatch-logs.html
- https://docs.datadoghq.com/security/default_rules/def-000-bop/
- https://oneuptime.com/blog/post/2026-02-12-integrate-cloudtrail-cloudwatch-logs/view
- https://www.intelligentdiscovery.io/controls/cloudtrail/cloudtrail-cloudwatch-integration
- https://aws.amazon.com/blogs/aws/cloudtrail-cloudwatch-integration-partners-too/
- https://www.binadox.com/blog/binadox-article-cloudtrail-integrated-with-cloudwatch/
- https://medium.com/@surveyogita1200/leveraging-the-power-of-aws-cloudtrail-with-aws-cloudwatch-a-complete-guide-e66d2b5b1bfa
- https://cloud-kb.sentinelone.com/migration/cloudtrail-cloudwatch-integration-disabled
- https://www.cloudanix.com/docs/aws/audit/cloudtrailmonitoring/rules/cloudtrail_integrated_cloudwatch_remediation
---

# cloudtrail-integrated-cloudwatch: CloudTrail CloudWatch Integration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9UnVjggFsugLN_wqA0WBQzXAbTuSfx-gqZUpbttjvBRKwMZ5An4UhcpgRPkWSSgrGSS7Ji-wcLA87M-Go2bPywb0SAiMi4FvYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudTrail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon CloudTrail logs are integrated with CloudWatch Logs for real-time monitoring and analysis.

## PoC

```yaml
id: cloudtrail-integrated-cloudwatch
info:
  name: CloudTrail CloudWatch Integration
  author: princechaddha
  severity: medium
  description: |
    Ensure Amazon CloudTrail logs are integrated with CloudWatch Logs for real-time monitoring and analysis.
  impact: |
    Without integration, detecting and responding to critical events or unauthorized actions within AWS environment could be delayed.
  remediation: |
    Enable CloudTrail log file validation and configure CloudWatch Logs to monitor CloudTrail log files. Create CloudWatch Alarms for specific events of interest.
  reference:
    - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/send-cloudtrail-events-to-cloudwatch-logs.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,cloudtrail,cloudwatch,aws-cloud-config
variables:
  region: "ap-south-1"

flow: |
  code(1)
  for(let CloudTrail of iterate(template.cloudtrailname)){
    set("trail", CloudTrail)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws cloudtrail list-trails --region $region --query 'Trails[*].Name' --output json

    extractors:
      - type: json
        name: cloudtrailname
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
        aws cloudtrail describe-trails --region $region --trail-name-list $trail --query 'trailList[*].CloudWatchLogsLogGroupArn'

    matchers:
      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - '"CloudTrail trail" + trail + " is not configured to send events to CloudWatch Logs for monitoring purposes"'
# digest: 4a0a00473045022079c294096ed170716849b5fb7d05822bd381caa9fcfef87b21ce761be412ea43022100b59348b2f6da4316675f81e0640c8c0c5530730d6dca6d63ea603a0cad3323c3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudtrail-integrated-cloudwatch-cloudtrail-cloudwatch-integration.yaml`](../../pocs/2025/2025_cloudtrail-integrated-cloudwatch-cloudtrail-cloudwatch-integration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-integrated-cloudwatch.yaml
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/send-cloudtrail-events-to-cloudwatch-logs.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/monitor-cloudtrail-log-files-with-cloudwatch-logs.html
- https://docs.datadoghq.com/security/default_rules/def-000-bop/
- https://oneuptime.com/blog/post/2026-02-12-integrate-cloudtrail-cloudwatch-logs/view
- https://www.intelligentdiscovery.io/controls/cloudtrail/cloudtrail-cloudwatch-integration
- https://aws.amazon.com/blogs/aws/cloudtrail-cloudwatch-integration-partners-too/
- https://www.binadox.com/blog/binadox-article-cloudtrail-integrated-with-cloudwatch/
- https://medium.com/@surveyogita1200/leveraging-the-power-of-aws-cloudtrail-with-aws-cloudwatch-a-complete-guide-e66d2b5b1bfa
- https://cloud-kb.sentinelone.com/migration/cloudtrail-cloudwatch-integration-disabled
- https://www.cloudanix.com/docs/aws/audit/cloudtrailmonitoring/rules/cloudtrail_integrated_cloudwatch_remediation
