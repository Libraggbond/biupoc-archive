---
title: 'iam-unapproved-policy: Unapproved IAM Policy Attachments'
cve: ''
severity: 高危
type: ''
vendor: ''
product: iam-unapproved-policy
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-unapproved-policy.yaml
biupoc_url: https://poc.biu.life/ti/xaAuCVnCCMS90mrYcHRQ0V0mhFVNu1lFrWFX1XvoTkWLf86FQBc8A0J_WEFI6kdnwLahJbBjQ35LqisBC2hFPZAeRuVj
references:
- https://www.binadox.com/blog/binadox-article-unapproved-iam-policy-in-use/
- https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html
- https://repost.aws/articles/ARSNRU1jZiTeGxb2WFpUtrEQ/preventing-direct-iam-user-policy-attachments-across-your-organization
- https://detection.fyi/elastic/detection-rules/integrations/aws/privilege_escalation_iam_customer_managed_policy_attached_to_role/
- https://www.binadox.com/blog/binadox-article-unapproved-iam-users-existence/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/iam-role-policy-too-permissive.html
---

# iam-unapproved-policy: Unapproved IAM Policy Attachments

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xaAuCVnCCMS90mrYcHRQ0V0mhFVNu1lFrWFX1XvoTkWLf86FQBc8A0J_WEFI6kdnwLahJbBjQ35LqisBC2hFPZAeRuVj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：iam-unapproved-policy
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for the attachment of unapproved Amazon IAM managed policies to IAM roles, users, or groups, ensuring compliance with organizational access policies

## PoC

```yaml
id: iam-unapproved-policy
info:
  name: Unapproved IAM Policy Attachments
  author: princechaddha
  severity: high
  description: |
    Checks for the attachment of unapproved Amazon IAM managed policies to IAM roles, users, or groups, ensuring compliance with organizational access policies
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/iam/get-policy.html
  tags: cloud,devops,aws,amazon,iam,ssl,tls,aws-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws iam get-policy  --policy-arn arn:aws:iam::aws:policy/AmazonRDSFullAccess  --query 'Policy.{"AttachmentCount": AttachmentCount}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "AttachmentCount"

      - type: word
        part: body
        words:
          - '"AttachmentCount": 0'
        negative: true

    extractors:

      - type: dsl
        dsl:
          - '"Unapproved IAM policy is used within your AWS cloud account"'
# digest: 4b0a00483046022100cdd6b0920f4ce3c606a33251020083ad789e1ae54aa7687c8396b8c37d8f237a022100ecfd880380fd88e62ec2dcd015543d9be876e70e84894d446b028405fd1c167b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iam-unapproved-policy-unapproved-iam-policy-attachments.yaml`](../../pocs/2025/2025_iam-unapproved-policy-unapproved-iam-policy-attachments.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-unapproved-policy.yaml
- https://www.binadox.com/blog/binadox-article-unapproved-iam-policy-in-use/
- https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html
- https://repost.aws/articles/ARSNRU1jZiTeGxb2WFpUtrEQ/preventing-direct-iam-user-policy-attachments-across-your-organization
- https://detection.fyi/elastic/detection-rules/integrations/aws/privilege_escalation_iam_customer_managed_policy_attached_to_role/
- https://www.binadox.com/blog/binadox-article-unapproved-iam-users-existence/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/iam-role-policy-too-permissive.html
