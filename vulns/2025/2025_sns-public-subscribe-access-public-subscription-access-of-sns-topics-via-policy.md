---
title: 'sns-public-subscribe-access: Public Subscription Access of SNS Topics via Policy'
cve: ''
severity: 高危
type: ''
vendor: ''
product: SNS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/sns/sns-public-subscribe-access.yaml
biupoc_url: https://poc.biu.life/ti/McS3eqONtQUM3MyEaueSH1r-_wv4DYb-PLD5YRSPUUeUP8pNClCPPIdxqAEP8lKmpeSzhiMTuNVK99DNxQMu8h5r68K2GZFAmkZhoCrNs_4IumRe2xTFo04mAUA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/sns/sns-public-subscribe-access.yaml
- https://github.com/projectdiscovery/nuclei-templates/tree/main/cloud/aws/sns
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.aws.amazon.com/sns/latest/dg/sns-access-policy-language-api-permissions-reference.html
- https://docs.aws.amazon.com/sns/latest/dg/sns-using-identity-based-policies.html
- https://docs.aws.amazon.com/sns/latest/dg/sns-access-policy-use-cases.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
---

# sns-public-subscribe-access: Public Subscription Access of SNS Topics via Policy

> 数据来源：[BiuPoC](https://poc.biu.life/ti/McS3eqONtQUM3MyEaueSH1r-_wv4DYb-PLD5YRSPUUeUP8pNClCPPIdxqAEP8lKmpeSzhiMTuNVK99DNxQMu8h5r68K2GZFAmkZhoCrNs_4IumRe2xTFo04mAUA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SNS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This template checks if Amazon SNS topics are configured to allow public subscription access via topic policies.

## PoC

```yaml
id: sns-public-subscribe-access

info:
  name: Public Subscription Access of SNS Topics via Policy
  author: Ritesh_Gohil(#L4stPL4Y3R)
  severity: high
  description: |
    This template checks if Amazon SNS topics are configured to allow public subscription access via topic policies.
  reference:
    - https://docs.aws.amazon.com/sns/latest/api/API_GetTopicAttributes.html
  tags: cloud,devops,aws,amazon,sns,aws-cloud-config

flow: |
  code(1)
  for (let topicArn of iterate(template.topics)) {
    set("topicArn", topicArn)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws sns list-topics --query 'Topics[*].TopicArn'

    extractors:
      - type: json
        internal: true
        name: topics
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      aws sns get-topic-attributes --topic-arn $topicArn --query Attributes.Policy --output text

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"Effect":"Allow"'

      - type: word
        part: body
        words:
          - '"Principal":{"AWS":"*"}'

      - type: word
        part: body
        words:
          - '"Action":"SNS:Subscribe"'

      - type: regex
        part: body
        negative: true
        regex:
          - '"Condition"'

    extractors:
      - type: dsl
        dsl:
          - '"The SNS topic " + topicArn + " allows public subscription via Policy"'
# digest: 4a0a004730450221008a967d8e5c9942beefab71caa02bdc0fd01121f2c88254d8a37296a941f8e02c02200d45a3425f5011f61061b5004635f3ad9407bcd88ae47fcda6afc63e883b432d:366f2a24c8eb519f6968bd8801c08ebe
```

独立文件：[`pocs/2025/2025_sns-public-subscribe-access-public-subscription-access-of-sns-topics-via-policy.yaml`](../../pocs/2025/2025_sns-public-subscribe-access-public-subscription-access-of-sns-topics-via-policy.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/sns/sns-public-subscribe-access.yaml
- https://github.com/projectdiscovery/nuclei-templates/tree/main/cloud/aws/sns
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.aws.amazon.com/sns/latest/dg/sns-access-policy-language-api-permissions-reference.html
- https://docs.aws.amazon.com/sns/latest/dg/sns-using-identity-based-policies.html
- https://docs.aws.amazon.com/sns/latest/dg/sns-access-policy-use-cases.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
