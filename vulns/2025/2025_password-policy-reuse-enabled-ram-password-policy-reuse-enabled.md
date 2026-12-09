---
title: 'password-policy-reuse-enabled: RAM Password Policy Reuse - Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: RAM Password Policy Reuse
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-reuse-enabled.yaml
biupoc_url: https://poc.biu.life/ti/YH-0e0f0ggBIW6cVjJFP3qfIKiKij9klJVpz3m86shZEYWncaAwF7CJOhbuRxhUDjJA52UcFHjhJLU7r8mSZ53o2Cfa09Len6jcqOQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.alibabacloud.com/help/en/ram/developer-reference/api-ram-2015-05-01-setpasswordpolicy
- https://guides.spectralops.io/docs/tfalcld031
---

# password-policy-reuse-enabled: RAM Password Policy Reuse - Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YH-0e0f0ggBIW6cVjJFP3qfIKiKij9klJVpz3m86shZEYWncaAwF7CJOhbuRxhUDjJA52UcFHjhJLU7r8mSZ53o2Cfa09Len6jcqOQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：RAM Password Policy Reuse
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Alibaba Cloud RAM (Resource Access Management) password policy reuse is disabled, meaning users are not restricted from reusing old passwords. This lack of a configured password history policy increases the risk of users reusing weak, previously compromised, or easily guessable passwords, which could lead to unauthorized access.

## PoC

```yaml
id: password-policy-reuse-enabled

info:
  name: RAM Password Policy Reuse - Enabled
  author: DhiyaneshDK
  severity: medium
  description: |
    The Alibaba Cloud RAM (Resource Access Management) password policy reuse is disabled, meaning users are not restricted from reusing old passwords. This lack of a configured password history policy increases the risk of users reusing weak, previously compromised, or easily guessable passwords, which could lead to unauthorized access.
  reference:
    - https://www.alibabacloud.com/help/en/ram/user-guide/configure-a-password-policy-for-ram-users
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/prevent-password-reuse-password-policy.html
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
          - '"PasswordReusePrevention": 0'

    extractors:
      - type: dsl
        dsl:
          - '"RAM Password Policy Allows Users Re-Use Old Password "'
# digest: 4a0a00473045022038d771b00b065b69552986f0255e955ada91cf894490f78ccd8dfd884cd45d54022100b2615506c64bcd841fef1b4d99c7c65d10acfce3feb2022405ab01f749c5834a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-policy-reuse-enabled-ram-password-policy-reuse-enabled.yaml`](../../pocs/2025/2025_password-policy-reuse-enabled-ram-password-policy-reuse-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-reuse-enabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.alibabacloud.com/help/en/ram/developer-reference/api-ram-2015-05-01-setpasswordpolicy
- https://guides.spectralops.io/docs/tfalcld031
