---
title: 'password-policy-num-unconfigured: RAM Password Policy requires atleast One Number - Unconfigured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: RAM Password Policy
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-num-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/xvUn63Pz1VfG6YpG69zcSqPA8LJrZakV19CqvV630T2xtbLm3mVWUqSn04QjRq-V3iW6Zt5iHdi4_J3oqr1XV9rP3fqycMHS-QdMGjZh5SaU-cyH5FbYJPT177g6PcywtwVg1T4LLg
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://guides.spectralops.io/docs/tfalcld029
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/require-number-password-policy.html
- https://hub.prowler.com/check/ram_password_policy_number
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-iam-policies/ensure-alibaba-cloud-ram-password-policy-requires-at-least-one-number
- https://github.com/bridgecrewio/checkov/blob/main/checkov/terraform/checks/resource/alicloud/RAMPasswordPolicyNumber.py
---

# password-policy-num-unconfigured: RAM Password Policy requires atleast One Number - Unconfigured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xvUn63Pz1VfG6YpG69zcSqPA8LJrZakV19CqvV630T2xtbLm3mVWUqSn04QjRq-V3iW6Zt5iHdi4_J3oqr1XV9rP3fqycMHS-QdMGjZh5SaU-cyH5FbYJPT177g6PcywtwVg1T4LLg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：RAM Password Policy
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Alibaba RAM password policy does not enforce the inclusion of at least one numeric character, increasing the risk of weak passwords and potential unauthorized access.

## PoC

```yaml
id: password-policy-num-unconfigured

info:
  name: RAM Password Policy requires atleast One Number - Unconfigured
  author: DhiyaneshDK
  severity: medium
  description: |
    The Alibaba RAM password policy does not enforce the inclusion of at least one numeric character, increasing the risk of weak passwords and potential unauthorized access.
  reference:
    - https://www.alibabacloud.com/help/en/ram/user-guide/configure-a-password-policy-for-ram-users
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/require-number-password-policy.html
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
          - '"RequireNumbers": false'

    extractors:
      - type: dsl
        dsl:
          - '"RAM Password Policy Does not contain One Number "'
# digest: 490a00463044022020adf9739a13e0165e1c00e9ee425937191afd8c32a862f78383aa8901adc959022036afc09b6c217d87bdda0309426e4c5780459da865ee72c378f8e7a8872dd641:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-policy-num-unconfigured-ram-password-policy-requires-atleast-one-number-unconfigu.yaml`](../../pocs/2025/2025_password-policy-num-unconfigured-ram-password-policy-requires-atleast-one-number-unconfigu.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-num-unconfigured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://guides.spectralops.io/docs/tfalcld029
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/require-number-password-policy.html
- https://hub.prowler.com/check/ram_password_policy_number
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-iam-policies/ensure-alibaba-cloud-ram-password-policy-requires-at-least-one-number
- https://github.com/bridgecrewio/checkov/blob/main/checkov/terraform/checks/resource/alicloud/RAMPasswordPolicyNumber.py
