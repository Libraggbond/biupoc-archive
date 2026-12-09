---
title: 'iam-user-password-change: Enable Self-Service Password Change for IAM Users'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Iam User Password Change
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-user-password-change.yaml
biupoc_url: https://poc.biu.life/ti/SGsyNENrHPr8_MIegocWWh9aCJm_AjXC9gmyxrD8jCe7a6ntKVtpcnqEx0UbnRMxg8TtutNgOxeS0BUoC3RxuTmK1-jcAmKPsDDKofySm4JAE2qMXOY3fTbt
references:
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_enable-user-change.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_user-change-own.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_admin-change-user.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_my-sec-creds-self-manage-password-only.html
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/aws-allow-user-change-password.html
- https://serverfault.com/questions/992027/aws-iam-wont-let-my-users-change-their-passwords
---

# iam-user-password-change: Enable Self-Service Password Change for IAM Users

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SGsyNENrHPr8_MIegocWWh9aCJm_AjXC9gmyxrD8jCe7a6ntKVtpcnqEx0UbnRMxg8TtutNgOxeS0BUoC3RxuTmK1-jcAmKPsDDKofySm4JAE2qMXOY3fTbt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Iam User Password Change
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies that all Amazon IAM users have permissions to change their own console passwords, allowing access to 'iam:ChangePassword' for their accounts and 'iam:GetAccountPasswordPolicy' action.

## PoC

```yaml
id: iam-user-password-change
info:
  name: Enable Self-Service Password Change for IAM Users
  author: princechaddha
  severity: high
  description: |
    Verifies that all Amazon IAM users have permissions to change their own console passwords, allowing access to 'iam:ChangePassword' for their accounts and 'iam:GetAccountPasswordPolicy' action.
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/iam/get-account-password-policy.html
  tags: cloud,devops,aws,amazon,iam,aws-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws iam get-account-password-policy --query 'PasswordPolicy.AllowUsersToChangePassword'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"AllowUsersToChangePassword Policy is not enabled in your AWS account"'
# digest: 490a0046304402206bd744f6df0e569c9634f618174512b28065776339fff87a4f1d17356a433ffe022056631adaab285577d9c4c2c30749b91fbfb81d169bc1759bdd237fb845908bae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iam-user-password-change-enable-self-service-password-change-for-iam-users.yaml`](../../pocs/2025/2025_iam-user-password-change-enable-self-service-password-change-for-iam-users.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-user-password-change.yaml
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_enable-user-change.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_user-change-own.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_admin-change-user.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_my-sec-creds-self-manage-password-only.html
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/aws-allow-user-change-password.html
- https://serverfault.com/questions/992027/aws-iam-wont-let-my-users-change-their-passwords
