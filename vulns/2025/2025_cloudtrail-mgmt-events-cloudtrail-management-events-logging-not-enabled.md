---
title: 'cloudtrail-mgmt-events: CloudTrail Management Events Logging Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudTrail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-mgmt-events.yaml
biupoc_url: https://poc.biu.life/ti/dsd36OVst6kDO5c69IgC1jIv5AeXJQgcGJqAwEHWX1nNsessfK_s9hpnaEAB78ziQTi7209cNq_pCHWm3Hqi1jSjVeeXPntv5WvOdBPqAzruXjdDd70
references:
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/logging-1
- https://repost.aws/questions/QUzDn5qaJYRNGGlGt8xhmT4A/kms-events-are-not-being-excluded-form-cloudtrail-management-events
- https://github.com/nccgroup/ScoutSuite/issues/1668
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-events.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudTrail/management-events.html
- https://repost.aws/knowledge-center/cloudtrail-data-management-events
- https://support.icompaas.com/support/solutions/articles/62000233457-ensure-cloudtrail-logging-management-events-in-all-regions-
- https://www.intelligentdiscovery.io/controls/cloudtrail/cloudtrail-management-events
---

# cloudtrail-mgmt-events: CloudTrail Management Events Logging Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dsd36OVst6kDO5c69IgC1jIv5AeXJQgcGJqAwEHWX1nNsessfK_s9hpnaEAB78ziQTi7209cNq_pCHWm3Hqi1jSjVeeXPntv5WvOdBPqAzruXjdDd70) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudTrail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures Amazon CloudTrail trails are configured to log management events, capturing crucial API calls and console actions for security and audit purposes.

## PoC

```yaml
id: cloudtrail-mgmt-events
info:
  name: CloudTrail Management Events Logging Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensures Amazon CloudTrail trails are configured to log management events, capturing crucial API calls and console actions for security and audit purposes.
  impact: |
    Failure to log management events can lead to insufficient audit trails, hindering the ability to investigate and respond to suspicious activities.
  remediation: |
    Enable management event logging in CloudTrail by creating a new trail or updating existing trails to include management events.
  reference:
    - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-and-data-events-with-cloudtrail.html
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
         aws cloudtrail get-event-selectors --region $region --trail-name $trail --query 'EventSelectors[*].IncludeManagementEvents'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"CloudTrail trail" + trail + " is not configured to capture management operations performed on your AWS cloud resources"'
# digest: 4b0a00483046022100c23af41ffe65ebbf7f4ea184345be1af712eb20af947b75194e060e21952e352022100b20648518cb36f80a826bfe23d60bda79468590ec8a3a9a34a412a45213a72ea:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudtrail-mgmt-events-cloudtrail-management-events-logging-not-enabled.yaml`](../../pocs/2025/2025_cloudtrail-mgmt-events-cloudtrail-management-events-logging-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-mgmt-events.yaml
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/logging-1
- https://repost.aws/questions/QUzDn5qaJYRNGGlGt8xhmT4A/kms-events-are-not-being-excluded-form-cloudtrail-management-events
- https://github.com/nccgroup/ScoutSuite/issues/1668
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-events.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudTrail/management-events.html
- https://repost.aws/knowledge-center/cloudtrail-data-management-events
- https://support.icompaas.com/support/solutions/articles/62000233457-ensure-cloudtrail-logging-management-events-in-all-regions-
- https://www.intelligentdiscovery.io/controls/cloudtrail/cloudtrail-management-events
