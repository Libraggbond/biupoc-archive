---
title: 'cloudtrail-disabled: CloudTrail Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: CloudTrail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-disabled.yaml
biupoc_url: https://poc.biu.life/ti/iWxWc8MisB56ClDsoBgA6VLUQdYKh4DsZe9-Cw5FfxgWJGDMALjPo09r-L9ui1Lcc6a2rNie
references:
- https://www.abstract.security/blog/how-attackers-disable-cloudtrail-without-calling-stoplogging-or-deletetrail
- https://lantern.splunk.com/Observability_Use_Cases/Monitor_Business/Monitoring_an_Amazon_Web_Services_environment/Disabled_AWS_CloudTrail_logging
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/cloudtrail_logging_disabled/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-aws-cloudtrail-logging-is-enabled
- https://orca.security/resources/blog/cloudtrail-bucket-mfa-delete-is-disabled/
- https://repost.aws/questions/QU_AzNxkMBQJ2X2IuJ59USlA/is-there-a-way-to-find-which-account-in-the-organization-has-cloudtrail-disabled
- https://detectioninthe.cloud/ttps/defense_evasion/cloudtrail_disable_trail/
- https://www.vectra.ai/detections/aws-logging-disabled
- https://stratus-red-team.cloud/attack-techniques/AWS/aws.defense-evasion.cloudtrail-event-selectors/
- https://itnerd.blog/2026/03/31/new-research-shows-how-attackers-silently-disable-aws-cloudtrail-without-triggering-alerts/
---

# cloudtrail-disabled: CloudTrail Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iWxWc8MisB56ClDsoBgA6VLUQdYKh4DsZe9-Cw5FfxgWJGDMALjPo09r-L9ui1Lcc6a2rNie) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：CloudTrail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures AWS CloudTrail is enabled in all regions to monitor and record account activity across your AWS infrastructure, enhancing security and compliance.

## PoC

```yaml
id: cloudtrail-disabled
info:
  name: CloudTrail Disabled
  author: princechaddha
  severity: high
  description: |
    Ensures AWS CloudTrail is enabled in all regions to monitor and record account activity across your AWS infrastructure, enhancing security and compliance.
  impact: |
    Lack of region-wide CloudTrail logging can lead to insufficient visibility into account activities, hindering anomaly detection and forensic analysis.
  remediation: |
    Enable CloudTrail in all AWS regions through the AWS Management Console or CLI to ensure comprehensive activity logging and monitoring.
  reference:
    - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-getting-started.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,cloudtrail,aws-cloud-config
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
         aws cloudtrail describe-trails --region $region --trail-name-list $trail --query 'trailList[*].IsMultiRegionTrail'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"CloudTrail trail" + trail + " is not configured to receive log files from all the AWS cloud regions"'
# digest: 4b0a00483046022100fca761ce5c95eeb781ebd2afec0ffa1659a8ea317ac44814ba9f866e086e0836022100c1eb1a17e68513ab1dea8246ee974a9ccfbfa55b77be8f0f9d2434a5f927c6cb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudtrail-disabled-cloudtrail-disabled.yaml`](../../pocs/2025/2025_cloudtrail-disabled-cloudtrail-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-disabled.yaml
- https://www.abstract.security/blog/how-attackers-disable-cloudtrail-without-calling-stoplogging-or-deletetrail
- https://lantern.splunk.com/Observability_Use_Cases/Monitor_Business/Monitoring_an_Amazon_Web_Services_environment/Disabled_AWS_CloudTrail_logging
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/cloudtrail_logging_disabled/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-aws-cloudtrail-logging-is-enabled
- https://orca.security/resources/blog/cloudtrail-bucket-mfa-delete-is-disabled/
- https://repost.aws/questions/QU_AzNxkMBQJ2X2IuJ59USlA/is-there-a-way-to-find-which-account-in-the-organization-has-cloudtrail-disabled
- https://detectioninthe.cloud/ttps/defense_evasion/cloudtrail_disable_trail/
- https://www.vectra.ai/detections/aws-logging-disabled
- https://stratus-red-team.cloud/attack-techniques/AWS/aws.defense-evasion.cloudtrail-event-selectors/
- https://itnerd.blog/2026/03/31/new-research-shows-how-attackers-silently-disable-aws-cloudtrail-without-triggering-alerts/
