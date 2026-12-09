---
title: 'iam-password-policy: IAM Password Policy Not Configured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: IAMPASSWORDPOLICY
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-password-policy.yaml
biupoc_url: https://poc.biu.life/ti/Ljky95-chRcKZC4v2OeRGWnqE1FcABdrCqGTUEAhCjiRrkVPlURXBNySjbxVVJCrsbnBP8EVBRDCkMybSS2mPY91qCiL1Q
references:
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_account-policy.html
- https://docs.aws.amazon.com/config/latest/developerguide/iam-password-policy.html
- https://repost.aws/articles/AR8GOq_vleRmuuSM6BpAEWkg/automating-iam-password-policy-configuration-across-your-organization
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/password-policy.html
- https://serverfault.com/questions/992027/aws-iam-wont-let-my-users-change-their-passwords
- https://github.com/aws-samples/devlab-iam-password-policy
- https://oneuptime.com/blog/post/2026-02-12-create-iam-password-policies/view
- https://repost.aws/questions/QUlaKYr8I5SsWIwUC9mzLBJg/updating-password-policy-in-all-child-accounts
- https://medium.com/@richardsantiago_38987/iam-password-policies-groups-users-and-creating-iam-policies-for-resources-eabd3d5ba311
- https://www.youtube.com/watch?v=f9LXMTLqZQ8
---

# iam-password-policy: IAM Password Policy Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ljky95-chRcKZC4v2OeRGWnqE1FcABdrCqGTUEAhCjiRrkVPlURXBNySjbxVVJCrsbnBP8EVBRDCkMybSS2mPY91qCiL1Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：IAMPASSWORDPOLICY
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies that Amazon IAM users adhere to a strong password policy, including requirements for minimum length, expiration, and pattern

## PoC

```yaml
id: iam-password-policy
info:
  name: IAM Password Policy Not Configured
  author: princechaddha
  severity: medium
  description: |
    Verifies that Amazon IAM users adhere to a strong password policy, including requirements for minimum length, expiration, and pattern
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/iam/get-account-password-policy.html
  tags: cloud,devops,aws,amazon,iam,aws-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws iam get-account-password-policy

    matchers:
      - type: word
        words:
          - "NoSuchEntity"

    extractors:
      - type: dsl
        dsl:
          - '"AWS cloud account is not configured with a custom IAM password policy"'
# digest: 4b0a004830460221008b9f96cd3ec0ecb7f1de8e6c08a6d0161aa0631f10a620e04f2d84028b4e3dcf022100d4cb25db3be1e191a13eadf958d3efc48ab53a3dd983c01c52284c371275d065:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iam-password-policy-iam-password-policy-not-configured.yaml`](../../pocs/2025/2025_iam-password-policy-iam-password-policy-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-password-policy.yaml
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_account-policy.html
- https://docs.aws.amazon.com/config/latest/developerguide/iam-password-policy.html
- https://repost.aws/articles/AR8GOq_vleRmuuSM6BpAEWkg/automating-iam-password-policy-configuration-across-your-organization
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/password-policy.html
- https://serverfault.com/questions/992027/aws-iam-wont-let-my-users-change-their-passwords
- https://github.com/aws-samples/devlab-iam-password-policy
- https://oneuptime.com/blog/post/2026-02-12-create-iam-password-policies/view
- https://repost.aws/questions/QUlaKYr8I5SsWIwUC9mzLBJg/updating-password-policy-in-all-child-accounts
- https://medium.com/@richardsantiago_38987/iam-password-policies-groups-users-and-creating-iam-policies-for-resources-eabd3d5ba311
- https://www.youtube.com/watch?v=f9LXMTLqZQ8
