---
title: 'iam-root-mfa: MFA not enabled on AWS Root Account'
cve: ''
severity: 高危
type: ''
vendor: ''
product: iam root mfa
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-root-mfa.yaml
biupoc_url: https://poc.biu.life/ti/hVLiV66SMMr8lcaf6jo5UBiE9jd0MO_hwZCCjgDSiajj2DjzMrOjUYPpO8HgP6Luepaw9Ro9GQLwsyfXjCkY5x0pS2QptyTN
references:
- https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-virt-mfa-for-root.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-mfa-for-root.html
- https://docs.aws.amazon.com/config/latest/developerguide/root-account-mfa-enabled.html
- https://repost.aws/questions/QUXqKU_b3xSRuFxzylADH4RQ/security-hub-iam-9-mfa-should-be-enabled-for-the-root-user-finding
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/root-mfa-enabled.html
- https://aws.amazon.com/blogs/security/reset-your-aws-root-accounts-lost-mfa-device-faster-by-using-the-aws-management-console/
- https://kloudle.com/academy/how-to-enable-mfa-for-aws-root-user/
- https://github.com/pentestify/security-remediation-guides/blob/master/en/aws/iam/root-mfa-enabled.md
---

# iam-root-mfa: MFA not enabled on AWS Root Account

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hVLiV66SMMr8lcaf6jo5UBiE9jd0MO_hwZCCjgDSiajj2DjzMrOjUYPpO8HgP6Luepaw9Ro9GQLwsyfXjCkY5x0pS2QptyTN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：iam root mfa
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Multi-Factor Authentication (MFA) is enabled for the AWS root account

## PoC

```yaml
id: iam-root-mfa
info:
  name: MFA not enabled on AWS Root Account
  author: princechaddha
  severity: high
  description: |
    Checks if Multi-Factor Authentication (MFA) is enabled for the AWS root account
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/iam/get-account-summary.html
  tags: cloud,devops,aws,amazon,iam,aws-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws iam get-account-summary | jq -r '.SummaryMap.AccountMFAEnabled'

    matchers:
      - type: word
        words:
          - "0"

    extractors:
      - type: dsl
        dsl:
          - '"MFA is not enabled on your AWS Root account"'
# digest: 4a0a00473045022100d201d32b0da13fa8e03a3a9fef2626d353aa472e1372bd17988dda8bb9ed6c9a022043264b286449598c5863fcf4ebf279221f5e85c142e61fb684bb7b0c6f473565:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iam-root-mfa-mfa-not-enabled-on-aws-root-account.yaml`](../../pocs/2025/2025_iam-root-mfa-mfa-not-enabled-on-aws-root-account.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-root-mfa.yaml
- https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-virt-mfa-for-root.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-mfa-for-root.html
- https://docs.aws.amazon.com/config/latest/developerguide/root-account-mfa-enabled.html
- https://repost.aws/questions/QUXqKU_b3xSRuFxzylADH4RQ/security-hub-iam-9-mfa-should-be-enabled-for-the-root-user-finding
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/root-mfa-enabled.html
- https://aws.amazon.com/blogs/security/reset-your-aws-root-accounts-lost-mfa-device-faster-by-using-the-aws-management-console/
- https://kloudle.com/academy/how-to-enable-mfa-for-aws-root-user/
- https://github.com/pentestify/security-remediation-guides/blob/master/en/aws/iam/root-mfa-enabled.md
