---
title: 'password-policy-uppercase-unconfigured: RAM Password Policy requires atleast One Uppercase - Unconfigured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: password-policy-uppercase-unconfigured
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-uppercase-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/SNjGgb8nDwj5bKGAT3A1pvT9Wn3BQ_pQ-ZK8uNo27nBU5gb79lYsa78UmdLn3kIpFPG0Id5y7c26zRbULAlMkmVf0jYhDgBCmKT7vH-DmrD1xcDljszcB9lhotj-vXruEVLMqIbb9WA-
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/alicloud/ram_password_security_policy_not_require_at_least_one_uppercase_character/
- https://guides.spectralops.io/docs/tfalcld033
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-iam-policies/ensure-alibaba-cloud-ram-password-policy-requires-at-least-one-uppercase-letter
- https://hub.powerpipe.io/mods/turbot/steampipe-mod-alicloud-compliance/benchmarks/control.cis_v100_1_7
- https://github.com/bridgecrewio/checkov/blob/main/checkov/terraform/checks/resource/alicloud/RAMPasswordPolicyUppcaseLetter.py
- https://docs.boostsecurity.io/rules/CKV_ALI_19.html
- https://gsl.dome9.com/D9.ALI.IAM.10.html
---

# password-policy-uppercase-unconfigured: RAM Password Policy requires atleast One Uppercase - Unconfigured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SNjGgb8nDwj5bKGAT3A1pvT9Wn3BQ_pQ-ZK8uNo27nBU5gb79lYsa78UmdLn3kIpFPG0Id5y7c26zRbULAlMkmVf0jYhDgBCmKT7vH-DmrD1xcDljszcB9lhotj-vXruEVLMqIbb9WA-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：password-policy-uppercase-unconfigured
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Alibaba RAM password policy is not configured to require at least one uppercase letter in passwords. This misconfiguration may result in weak passwords, increasing the risk of unauthorized access.

## PoC

```yaml
id: password-policy-uppercase-unconfigured

info:
  name: RAM Password Policy requires atleast One Uppercase - Unconfigured
  author: DhiyaneshDK
  severity: medium
  description: |
    The Alibaba RAM password policy is not configured to require at least one uppercase letter in passwords. This misconfiguration may result in weak passwords, increasing the risk of unauthorized access.
  reference:
    - https://www.alibabacloud.com/help/en/ram/user-guide/configure-a-password-policy-for-ram-users
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/uppercase-letter-password-policy.html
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

    matchers:
      - type: word
        name: policy
        words:
          - '"RequireUppercaseCharacters": false'

    extractors:
      - type: dsl
        dsl:
          - '"RAM Password Policy Does not contain One Uppercase "'
# digest: 4a0a00473045022100c499cd44ffa83f03e9c8fb263c637807c5715cb8e91ee70177758ccf4bb30a1b0220761da466ac954977004228aebfb485f970d35c750c42647a60d86e8b7788bac6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-policy-uppercase-unconfigured-ram-password-policy-requires-atleast-one-uppercase.yaml`](../../pocs/2025/2025_password-policy-uppercase-unconfigured-ram-password-policy-requires-atleast-one-uppercase.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-uppercase-unconfigured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/alicloud/ram_password_security_policy_not_require_at_least_one_uppercase_character/
- https://guides.spectralops.io/docs/tfalcld033
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-iam-policies/ensure-alibaba-cloud-ram-password-policy-requires-at-least-one-uppercase-letter
- https://hub.powerpipe.io/mods/turbot/steampipe-mod-alicloud-compliance/benchmarks/control.cis_v100_1_7
- https://github.com/bridgecrewio/checkov/blob/main/checkov/terraform/checks/resource/alicloud/RAMPasswordPolicyUppcaseLetter.py
- https://docs.boostsecurity.io/rules/CKV_ALI_19.html
- https://gsl.dome9.com/D9.ALI.IAM.10.html
