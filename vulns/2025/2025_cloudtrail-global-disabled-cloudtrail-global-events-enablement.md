---
title: 'cloudtrail-global-disabled: CloudTrail Global Events Enablement'
cve: ''
severity: 高危
type: ''
vendor: ''
product: CloudTrail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-global-disabled.yaml
biupoc_url: https://poc.biu.life/ti/LY21Gq4xVabuPC4xKRcLFPDNPTehSlIC9T6LLRVrIYS_uv9hT6qO-7f7DBbSwrF1MWGgFIhFtS74d3xhj243iklMjvYBQ9msOnONaQ
references:
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html
- https://docs.datadoghq.com/security/default_rules/6c6-101-b03/
- https://hub.powerpipe.io/mods/turbot/tailpipe-mod-aws-cloudtrail-log-detections/benchmarks/detection.cloudtrail_trail_global_service_logging_disabled
- https://www.stream.security/rules/ensure-cloudtrail-trails-record-global-service-events
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-events.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudTrail/cloudtrail-enabled.html
- https://www.plerion.com/cloud-knowledge-base/ensure-cloudtrail-is-enabled-in-all-regions
- https://aws.amazon.com/blogs/mt/aws-cloudtrail-best-practices/
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/cloudtrail_multi_region_disabled/
---

# cloudtrail-global-disabled: CloudTrail Global Events Enablement

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LY21Gq4xVabuPC4xKRcLFPDNPTehSlIC9T6LLRVrIYS_uv9hT6qO-7f7DBbSwrF1MWGgFIhFtS74d3xhj243iklMjvYBQ9msOnONaQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：CloudTrail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon CloudTrail trails are configured to capture both regional and global API activity for enhanced security and compliance in your AWS account.

## PoC

```yaml
id: cloudtrail-global-disabled
info:
  name: CloudTrail Global Events Enablement
  author: princechaddha
  severity: high
  description: |
    Ensure Amazon CloudTrail trails are configured to capture both regional and global API activity for enhanced security and compliance in your AWS account.
  impact: |
    Lacking global event logging reduces visibility across AWS services that operate at the global level, potentially missing critical security and compliance data.
  remediation: |
    Enable global service logging in CloudTrail by creating or updating a trail to include global services. This ensures comprehensive activity monitoring.
  reference:
    - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-create-and-update-a-trail.html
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
         aws cloudtrail describe-trails --region $region --trail-name-list $trail --query 'trailList[*].IncludeGlobalServiceEvents'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"CloudTrail trail" + trail + " is not configured to record API calls for AWS global services"'
# digest: 4b0a00483046022100ad4752dd1f37d257de88d0a6b6355db49690bba904f5fbd3d45a1b7b38e1760e022100ec11a819b53b9e07542d121928b8ff464328ee9cb8eebca012f4cacfd3cb024f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudtrail-global-disabled-cloudtrail-global-events-enablement.yaml`](../../pocs/2025/2025_cloudtrail-global-disabled-cloudtrail-global-events-enablement.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-global-disabled.yaml
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html
- https://docs.datadoghq.com/security/default_rules/6c6-101-b03/
- https://hub.powerpipe.io/mods/turbot/tailpipe-mod-aws-cloudtrail-log-detections/benchmarks/detection.cloudtrail_trail_global_service_logging_disabled
- https://www.stream.security/rules/ensure-cloudtrail-trails-record-global-service-events
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-events.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudTrail/cloudtrail-enabled.html
- https://www.plerion.com/cloud-knowledge-base/ensure-cloudtrail-is-enabled-in-all-regions
- https://aws.amazon.com/blogs/mt/aws-cloudtrail-best-practices/
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/cloudtrail_multi_region_disabled/
