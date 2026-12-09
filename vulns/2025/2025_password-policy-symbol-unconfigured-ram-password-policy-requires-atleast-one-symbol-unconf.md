---
title: 'password-policy-symbol-unconfigured: RAM Password Policy requires atleast One Symbol - Unconfigured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: password-policy-symbol-unconfigured
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-symbol-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/WIwWdwAJQSEFHLAVHhDbchAeL71Oe09f_E1_HxmnU344qSXCZ1fR9d2vt1si0UfgUhS9T4izGjE9yVS85fY8w7MM2y-QXBrh_ZlxVAuwuuxZJUAeBMRghm8TZhCjQTuhEDpeq0_kNA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/require-symbol-password-policy.html
- https://hub.prowler.com/check/ram_password_policy_symbol
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-iam-policies/ensure-alibaba-cloud-ram-password-policy-requires-at-least-one-symbol
- https://github.com/bridgecrewio/checkov/blob/main/checkov/terraform/checks/resource/alicloud/RAMPasswordPolicySymbol.py
- https://guides.spectralops.io/docs/tfalcld030
- https://www.alibabacloud.com/help/en/ram/developer-reference/api-ram-2015-05-01-setpasswordpolicy
- https://docs.boostsecurity.io/rules/CKV_ALI_15.html
- https://www.checkov.io/5.Policy%20Index/all.html
---

# password-policy-symbol-unconfigured: RAM Password Policy requires atleast One Symbol - Unconfigured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WIwWdwAJQSEFHLAVHhDbchAeL71Oe09f_E1_HxmnU344qSXCZ1fR9d2vt1si0UfgUhS9T4izGjE9yVS85fY8w7MM2y-QXBrh_ZlxVAuwuuxZJUAeBMRghm8TZhCjQTuhEDpeq0_kNA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：password-policy-symbol-unconfigured
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Alibaba Cloud RAM password policy is unconfigured to require at least one symbol, leaving user accounts vulnerable to weak passwords. Enforcing this requirement is essential to ensure stronger, more secure passwords and reduce the risk of unauthorized access.

## PoC

```yaml
id: password-policy-symbol-unconfigured

info:
  name: RAM Password Policy requires atleast One Symbol - Unconfigured
  author: DhiyaneshDK
  severity: medium
  description: |
    The Alibaba Cloud RAM password policy is unconfigured to require at least one symbol, leaving user accounts vulnerable to weak passwords. Enforcing this requirement is essential to ensure stronger, more secure passwords and reduce the risk of unauthorized access.
  reference:
    - https://www.alibabacloud.com/help/en/ram/user-guide/configure-a-password-policy-for-ram-users
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/require-symbol-password-policy.html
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
          - '"RequireSymbols": false'

    extractors:
      - type: dsl
        dsl:
          - '"RAM Password Policy Does not contain One Symbol "'
# digest: 4b0a00483046022100fbcf64ed10963ef6c5ab722e556f906d1dc1de40dbe530d92050f8204af6e9b6022100d2c96ba77e32dbe2bb0467363d98de73b94dc328b9adae761a51a3b507e59334:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-policy-symbol-unconfigured-ram-password-policy-requires-atleast-one-symbol-unconf.yaml`](../../pocs/2025/2025_password-policy-symbol-unconfigured-ram-password-policy-requires-atleast-one-symbol-unconf.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-symbol-unconfigured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/require-symbol-password-policy.html
- https://hub.prowler.com/check/ram_password_policy_symbol
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-iam-policies/ensure-alibaba-cloud-ram-password-policy-requires-at-least-one-symbol
- https://github.com/bridgecrewio/checkov/blob/main/checkov/terraform/checks/resource/alicloud/RAMPasswordPolicySymbol.py
- https://guides.spectralops.io/docs/tfalcld030
- https://www.alibabacloud.com/help/en/ram/developer-reference/api-ram-2015-05-01-setpasswordpolicy
- https://docs.boostsecurity.io/rules/CKV_ALI_15.html
- https://www.checkov.io/5.Policy%20Index/all.html
