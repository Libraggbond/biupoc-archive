---
title: 'cloudtrail-data-events: CloudTrail S3 Data Events Logging'
cve: ''
severity: 低危
type: ''
vendor: ''
product: CloudTrail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-data-events.yaml
biupoc_url: https://poc.biu.life/ti/_nVcjHRo9NvWc60o-SAoCgsj62JC0rAovJx7V6COKAhrPxdyeEQe3dqUTWw0zRT9VHjRIY9KgdUN99OrE0hHaUdEg8gUpjqE
references:
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-s3-info.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-cloudtrail-logging-for-s3.html
- https://repost.aws/knowledge-center/find-cloudtrail-object-level-events
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html#logging-data-events
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudTrail/data-events.html
- https://stackoverflow.com/questions/76912637/aws-cloudtrail-with-s3-data-events-enabled-create-logging-loop
- https://repost.aws/knowledge-center/cloudtrail-data-management-events
---

# cloudtrail-data-events: CloudTrail S3 Data Events Logging

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_nVcjHRo9NvWc60o-SAoCgsj62JC0rAovJx7V6COKAhrPxdyeEQe3dqUTWw0zRT9VHjRIY9KgdUN99OrE0hHaUdEg8gUpjqE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：CloudTrail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon CloudTrail trails log S3 data events to monitor object-level operations like GetObject, DeleteObject, and PutObject.

## PoC

```yaml
id: cloudtrail-data-events
info:
  name: CloudTrail S3 Data Events Logging
  author: princechaddha
  severity: low
  description: |
    Ensure Amazon CloudTrail trails log S3 data events to monitor object-level operations like GetObject, DeleteObject, and PutObject.
  impact: |
    Without logging S3 data events, you lose visibility into object-level operations which could help detect unauthorized access or modifications.
  remediation: |
    Enable data event logging in CloudTrail for S3 buckets to ensure detailed activity monitoring and logging for better security and compliance.
  reference:
    - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,s3,cloudtrail,aws-cloud-config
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
         aws cloudtrail get-event-selectors --region $region --trail-name $trail --query 'EventSelectors[*].DataResources[]'

    matchers:
      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - '"CloudTrail trail" + trail + " is not configured to capture resource operations performed on or within an AWS cloud resource"'
# digest: 4b0a00483046022100d8d3d3939bb96ea7f7ede4cfb901cb01a7d9b4b1013bb775455332dc60c4d0e9022100d15ded970f22179552bc315212e51e4e8afb058dd5cfed5a4e7f020c4a16bba4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudtrail-data-events-cloudtrail-s3-data-events-logging.yaml`](../../pocs/2025/2025_cloudtrail-data-events-cloudtrail-s3-data-events-logging.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-data-events.yaml
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-s3-info.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-cloudtrail-logging-for-s3.html
- https://repost.aws/knowledge-center/find-cloudtrail-object-level-events
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html#logging-data-events
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudTrail/data-events.html
- https://stackoverflow.com/questions/76912637/aws-cloudtrail-with-s3-data-events-enabled-create-logging-loop
- https://repost.aws/knowledge-center/cloudtrail-data-management-events
