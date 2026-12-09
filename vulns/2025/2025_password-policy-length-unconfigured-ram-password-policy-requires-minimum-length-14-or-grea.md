---
title: 'password-policy-length-unconfigured: RAM Password Policy requires Minimum Length 14 or Greater'
cve: ''
severity: 中危
type: ''
vendor: ''
product: password-policy-length-unconfigured
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-length-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/-aEMANxddoIf489oguvEweu8kfF7eLNdsXVaoFEsdJxTZEl60QsdVWK50h9bMpLyR0fQ0OqDLnnMlmRZ2WXqPuo2c2ybIDIpD1gNvEQHTJpMY0cxyr0JergYMWWGBYylvFWS64DUt6aEvw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.plerion.com/cloud-knowledge-base/ensure-iam-password-policy-requires-minimum-length-of-14-or-greater
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:253e4d65132d644e45195d8498b5bf67
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/password-policy.html
- https://www.stream.security/rules/ensure-iam-password-policy-requires-minimum-length-of-14-or-greater
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/aws/iam/set-minimum-password-length/
- https://www.clouddefense.ai/compliance-rules/cis-v150/iam/cis-v150-1-8
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v4.0.1_L1.audit:83ed0f6ad33d18108a852246650271c1
- https://support.icompaas.com/support/solutions/articles/62000236331-ensure-iam-password-policy-requires-minimum-length-of-14-or-greater
- https://kloudle.com/academy/how-to-update-iam-password-policy-to-require-minimum-password-length-of-14-or-greater
- https://guides.spectralops.io/docs/d9_tf_aws_iam_05
---

# password-policy-length-unconfigured: RAM Password Policy requires Minimum Length 14 or Greater

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-aEMANxddoIf489oguvEweu8kfF7eLNdsXVaoFEsdJxTZEl60QsdVWK50h9bMpLyR0fQ0OqDLnnMlmRZ2WXqPuo2c2ybIDIpD1gNvEQHTJpMY0cxyr0JergYMWWGBYylvFWS64DUt6aEvw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：password-policy-length-unconfigured
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Alibaba RAM password policy is not configured to require a minimum length of 14 characters. This misconfiguration allows users to set shorter, potentially weaker passwords, increasing the risk of brute-force attacks.

## PoC

```yaml
id: password-policy-length-unconfigured

info:
  name: RAM Password Policy requires Minimum Length 14 or Greater
  author: DhiyaneshDK
  severity: medium
  description: |
    The Alibaba RAM password policy is not configured to require a minimum length of 14 characters. This misconfiguration allows users to set shorter, potentially weaker passwords, increasing the risk of brute-force attacks.
  reference:
    - https://www.alibabacloud.com/help/en/ram/user-guide/configure-a-password-policy-for-ram-users
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/require-14-characters-password-policy.html
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,alibaba-ram

variables:
  region: "cn-hangzhou"

self-contained: true

code:
  - engine:
      - sh
      - bash

    source: |
      aliyun ram GetPasswordPolicy --region $region


    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - \"MinimumPasswordLength\":\s*(1[4-9]|[2-9][0-9]{1,})
        negative: true

      - type: regex
        regex:
          - \"MinimumPasswordLength":\s*(\d|1[0-3])

    extractors:
      - type: dsl
        dsl:
          - '"RAM Password Policy Does not contain Minimum Length "'
# digest: 490a0046304402205d4196e02a5a3b0a4f7a8387344582cb697cd529c94f8b327a7b9c08de4945b002201f64123e410f44a14463f33f9b2bdd28b5c386eaa43fc7db3bf60ba2cf678ecf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-policy-length-unconfigured-ram-password-policy-requires-minimum-length-14-or-grea.yaml`](../../pocs/2025/2025_password-policy-length-unconfigured-ram-password-policy-requires-minimum-length-14-or-grea.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-length-unconfigured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.plerion.com/cloud-knowledge-base/ensure-iam-password-policy-requires-minimum-length-of-14-or-greater
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:253e4d65132d644e45195d8498b5bf67
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/password-policy.html
- https://www.stream.security/rules/ensure-iam-password-policy-requires-minimum-length-of-14-or-greater
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/aws/iam/set-minimum-password-length/
- https://www.clouddefense.ai/compliance-rules/cis-v150/iam/cis-v150-1-8
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v4.0.1_L1.audit:83ed0f6ad33d18108a852246650271c1
- https://support.icompaas.com/support/solutions/articles/62000236331-ensure-iam-password-policy-requires-minimum-length-of-14-or-greater
- https://kloudle.com/academy/how-to-update-iam-password-policy-to-require-minimum-password-length-of-14-or-greater
- https://guides.spectralops.io/docs/d9_tf_aws_iam_05
