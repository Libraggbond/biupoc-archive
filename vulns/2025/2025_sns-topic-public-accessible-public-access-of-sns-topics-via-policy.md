---
title: 'sns-topic-public-accessible: Public Access of SNS Topics via Policy'
cve: ''
severity: 高危
type: ''
vendor: ''
product: sns topic public accessible
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/sns/sns-topic-public-accessible.yaml
biupoc_url: https://poc.biu.life/ti/HBImnSGNJF4cs7Cv3yaa52aycxEZYopII50Bp4veZFJgIpAW1OZbl_iPD5Uy8I5Z_kM_9ZXrXWRfU7YWqhjIPbME0c0ytMlIOZpgk_HX_2A
references:
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/sns-topic-public-resource-policy/
- https://docs.aws.amazon.com/sns/latest/dg/sns-access-policy-use-cases.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-sns-topic-policy-is-not-public-by-only-allowing-specific-services-or-principals-to-access-it
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/sns_topic_is_publicly_accessible/
- https://docs.aws.amazon.com/sns/latest/dg/sns-security-best-practices.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://docs.aws.amazon.com/config/latest/developerguide/sns-topic-no-public-access.html
- https://github.com/prowler-cloud/prowler/issues/8326
- https://www.binadox.com/blog/binadox-article-sns-topic-exposed/
- https://docs.aws.amazon.com/sns/latest/dg/sns-access-policy-language-key-concepts.html
---

# sns-topic-public-accessible: Public Access of SNS Topics via Policy

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HBImnSGNJF4cs7Cv3yaa52aycxEZYopII50Bp4veZFJgIpAW1OZbl_iPD5Uy8I5Z_kM_9ZXrXWRfU7YWqhjIPbME0c0ytMlIOZpgk_HX_2A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：sns topic public accessible
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This template checks if Amazon SNS topics are configured to prevent public access via topic policies.

## PoC

```yaml
id: sns-topic-public-accessible

info:
  name: Public Access of SNS Topics via Policy
  author: Ritesh_Gohil(#L4stPL4Y3R)
  severity: high
  description: |
    This template checks if Amazon SNS topics are configured to prevent public access via topic policies.
  reference:
    - https://docs.aws.amazon.com/sns/latest/api/API_GetTopicAttributes.html
  metadata:
    max-request: 2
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

      - type: regex
        part: body
        negative: true
        regex:
          - '"Condition"'

    extractors:
      - type: dsl
        dsl:
          - '"The SNS topic " + topicArn + " is publicly accessible via Policy"'
# digest: 490a0046304402207477e3b96fefe9ff0041e38fa1a327abd5cc0e56707254ebc55eb58f972fecbc02203fb1b080abc19fc5e2726b4eb7a6df47a964df150c88c2764151cc4b9f310a93:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sns-topic-public-accessible-public-access-of-sns-topics-via-policy.yaml`](../../pocs/2025/2025_sns-topic-public-accessible-public-access-of-sns-topics-via-policy.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/sns/sns-topic-public-accessible.yaml
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/sns-topic-public-resource-policy/
- https://docs.aws.amazon.com/sns/latest/dg/sns-access-policy-use-cases.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-sns-topic-policy-is-not-public-by-only-allowing-specific-services-or-principals-to-access-it
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/sns_topic_is_publicly_accessible/
- https://docs.aws.amazon.com/sns/latest/dg/sns-security-best-practices.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://docs.aws.amazon.com/config/latest/developerguide/sns-topic-no-public-access.html
- https://github.com/prowler-cloud/prowler/issues/8326
- https://www.binadox.com/blog/binadox-article-sns-topic-exposed/
- https://docs.aws.amazon.com/sns/latest/dg/sns-access-policy-language-key-concepts.html
