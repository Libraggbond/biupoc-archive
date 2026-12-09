---
title: 'iam-full-admin-privileges: Overly Permissive IAM Policies'
cve: ''
severity: 高危
type: ''
vendor: ''
product: iam full admin privileges
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-full-admin-privileges.yaml
biupoc_url: https://poc.biu.life/ti/0WVGUHRz9pST_N7q3T6wUwuZcCh7KF6mEPc74uUtFdJr8rvS1XUm3L-aWC-VzmLyP3fjLzUt-hhjI1Y8HI-fMvrrN2QkdlCvg96yGTU4GRO8
references:
- https://www.plerion.com/cloud-knowledge-base/iam-policies-that-allow-full-administrative-privileges
- https://docs.aws.amazon.com/codeguru/detector-library/terraform/restrict-iam-admin-policy-terraform/
- https://www.binadox.com/blog/binadox-article-policies-with-full-administrative-privileges/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-iam-policies/bc-aws-iam-47
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:a8d78a1e8a21c2107e801642dfc56921
- https://medium.com/@KuboidSecureLayer/aws-iam-security-best-practices-why-over-permissive-access-is-your-biggest-cloud-risk-b39e9a0f6cae
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/iam-role-policy-too-permissive.html
- https://www.cloudsecuritypartners.com/blog/aws-top-10-risks-issue-5-eliminate-overly-permissive-iam-policies
- https://blog.securelayer7.net/overly-permissive-iam-policies/
- https://repost.aws/questions/QUB6UG9RwKSyakSXEyvotQ7A/iam-policies-with-full-administrative-privileges-and-mfa-questions
---

# iam-full-admin-privileges: Overly Permissive IAM Policies

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0WVGUHRz9pST_N7q3T6wUwuZcCh7KF6mEPc74uUtFdJr8rvS1XUm3L-aWC-VzmLyP3fjLzUt-hhjI1Y8HI-fMvrrN2QkdlCvg96yGTU4GRO8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：iam full admin privileges
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies that no Amazon IAM policies grant full administrative privileges, ensuring adherence to the Principle of Least Privilege

## PoC

```yaml
id: iam-full-admin-privileges
info:
  name: Overly Permissive IAM Policies
  author: princechaddha
  severity: high
  description: |
    Verifies that no Amazon IAM policies grant full administrative privileges, ensuring adherence to the Principle of Least Privilege
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/iam/get-policy-version.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,iam,aws-cloud-config

flow: |
  code(1)
  for(let PolicyName of iterate(template.policies)){
    set("policy", PolicyName)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws iam list-policies --scope Local --query 'Policies[*].Arn'

    extractors:
      - type: json # type of the extractor
        internal: true
        name: policies
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws iam get-policy-version --policy-arn $policy --version-id v1 --query 'PolicyVersion.Document'

    matchers:
      - type: word
        words:
          - '"Effect": "Allow"'
          - '"Action": "*"'
          - '"Resource": "*"'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - '"The IAM policy " + policy +" is Overly Permissive"'
# digest: 4a0a0047304502210098940409f5672fc1f68da9c1907754acea1d0241433323f390a792dd797e743c0220707d3a42896f419018cb2e0823eeffe4d2b6d582e98eda0a9362311f0d423bce:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iam-full-admin-privileges-overly-permissive-iam-policies.yaml`](../../pocs/2025/2025_iam-full-admin-privileges-overly-permissive-iam-policies.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-full-admin-privileges.yaml
- https://www.plerion.com/cloud-knowledge-base/iam-policies-that-allow-full-administrative-privileges
- https://docs.aws.amazon.com/codeguru/detector-library/terraform/restrict-iam-admin-policy-terraform/
- https://www.binadox.com/blog/binadox-article-policies-with-full-administrative-privileges/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-iam-policies/bc-aws-iam-47
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:a8d78a1e8a21c2107e801642dfc56921
- https://medium.com/@KuboidSecureLayer/aws-iam-security-best-practices-why-over-permissive-access-is-your-biggest-cloud-risk-b39e9a0f6cae
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/iam-role-policy-too-permissive.html
- https://www.cloudsecuritypartners.com/blog/aws-top-10-risks-issue-5-eliminate-overly-permissive-iam-policies
- https://blog.securelayer7.net/overly-permissive-iam-policies/
- https://repost.aws/questions/QUB6UG9RwKSyakSXEyvotQ7A/iam-policies-with-full-administrative-privileges-and-mfa-questions
