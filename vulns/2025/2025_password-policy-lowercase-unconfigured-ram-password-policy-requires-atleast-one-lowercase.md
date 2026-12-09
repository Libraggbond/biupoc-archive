---
title: 'password-policy-lowercase-unconfigured: RAM Password Policy requires atleast One Lowercase - Unconfigured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: RAM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-lowercase-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/XqCQREmTVF_7U4ATM7NZWueNteMyzvKEi_PPmmZQykuo-_X4FcpTY3WWOPUQPvqUmLVjCBxF_YMGC0vtjbIP39Ar0UkNWfwhWQU8io53plTNll-eYXqN_2fDMPbJK2xr5thmzGsvEGC_
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-iam-policies/ensure-alibaba-cloud-ram-password-policy-requires-at-least-one-lowercase-letter
- https://hub.powerpipe.io/mods/turbot/steampipe-mod-alicloud-compliance/benchmarks/control.cis_v100_1_8
- https://github.com/bridgecrewio/checkov/blob/main/checkov/terraform/checks/resource/alicloud/RAMPasswordPolicyLowercaseLetter.py
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/
- https://hub.steampipe.io/plugins/turbot/alicloud/queries/ram/example_ensure_ram_password_policy_requires_minimum_length_of_14_or_greater_cis_v1_1_11_
- https://docs.boostsecurity.io/rules/CKV_ALI_17.html
- https://hub.powerpipe.io/mods/turbot/steampipe-mod-alicloud-compliance/queries/ram_account_password_policy_one_lowercase_letter
- https://www.checkov.io/5.Policy%20Index/all.html
- https://docs.codeant.ai/infra_security_descriptions
---

# password-policy-lowercase-unconfigured: RAM Password Policy requires atleast One Lowercase - Unconfigured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XqCQREmTVF_7U4ATM7NZWueNteMyzvKEi_PPmmZQykuo-_X4FcpTY3WWOPUQPvqUmLVjCBxF_YMGC0vtjbIP39Ar0UkNWfwhWQU8io53plTNll-eYXqN_2fDMPbJK2xr5thmzGsvEGC_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：RAM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Alibaba RAM password policy is not configured to require at least one lowercase letter in passwords. This misconfiguration may result in weak passwords, increasing the risk of unauthorized access.

## PoC

```yaml
id: password-policy-lowercase-unconfigured

info:
  name: RAM Password Policy requires atleast One Lowercase - Unconfigured
  author: DhiyaneshDK
  severity: medium
  description: |
    The Alibaba RAM password policy is not configured to require at least one lowercase letter in passwords. This misconfiguration may result in weak passwords, increasing the risk of unauthorized access.
  reference:
    - https://www.alibabacloud.com/help/en/ram/user-guide/configure-a-password-policy-for-ram-users
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/lowercase-letter-password-policy.html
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
          - '"RequireLowercaseCharacters": false'

    extractors:
      - type: dsl
        dsl:
          - '"RAM Password Policy Does not contain One Lowercase "'
# digest: 4a0a00473045022058492c7376d065fd9a4bd5b0f6c3de42c2a7b15b7a4dff29f157fc0e69ec3e2f022100e845dd85858662f51084f880b16dc238a6c7f498a69cb478e8815f3cd9ede17d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-policy-lowercase-unconfigured-ram-password-policy-requires-atleast-one-lowercase.yaml`](../../pocs/2025/2025_password-policy-lowercase-unconfigured-ram-password-policy-requires-atleast-one-lowercase.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-lowercase-unconfigured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-iam-policies/ensure-alibaba-cloud-ram-password-policy-requires-at-least-one-lowercase-letter
- https://hub.powerpipe.io/mods/turbot/steampipe-mod-alicloud-compliance/benchmarks/control.cis_v100_1_8
- https://github.com/bridgecrewio/checkov/blob/main/checkov/terraform/checks/resource/alicloud/RAMPasswordPolicyLowercaseLetter.py
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/
- https://hub.steampipe.io/plugins/turbot/alicloud/queries/ram/example_ensure_ram_password_policy_requires_minimum_length_of_14_or_greater_cis_v1_1_11_
- https://docs.boostsecurity.io/rules/CKV_ALI_17.html
- https://hub.powerpipe.io/mods/turbot/steampipe-mod-alicloud-compliance/queries/ram_account_password_policy_one_lowercase_letter
- https://www.checkov.io/5.Policy%20Index/all.html
- https://docs.codeant.ai/infra_security_descriptions
