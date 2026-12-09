---
title: 'max-password-retry-disabled: Maximum Password Retry Constraint Policy - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Maximum Password Retry Constraint Policy
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/max-password-retry-disabled.yaml
biupoc_url: https://poc.biu.life/ti/p_VzK3n45h7ikE0QOg6qJy4et7Xz0HnVbL2Wk3iB5iPNqECqPW6sC5lfG-fi7L_nBY95J1rC4lxwc0DGwpZqLJWYCvgsuaCJDqMgc7B2kE423gmrAV4ja5KpbdA
references:
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.1.1
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
---

# max-password-retry-disabled: Maximum Password Retry Constraint Policy - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p_VzK3n45h7ikE0QOg6qJy4et7Xz0HnVbL2Wk3iB5iPNqECqPW6sC5lfG-fi7L_nBY95J1rC4lxwc0DGwpZqLJWYCvgsuaCJDqMgc7B2kE423gmrAV4ja5KpbdA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Maximum Password Retry Constraint Policy
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The password retry constraint policy for RAM (Resource Access Management) users in Alibaba Cloud is either disabled or not properly configured

## PoC

```yaml
id: max-password-retry-disabled

info:
  name: Maximum Password Retry Constraint Policy - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    The password retry constraint policy for RAM (Resource Access Management) users in Alibaba Cloud is either disabled or not properly configured
  reference:
    - https://www.alibabacloud.com/help/en/ram/user-guide/configure-a-password-policy-for-ram-users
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
          - '"MaxLoginAttemps": 0'

    extractors:
      - type: dsl
        dsl:
          - '"Maximum Password Retry Constraint Policy is Disabled "'
# digest: 4a0a00473045022100f3433183b0212970a977499997f3e2c24d64c9450e10fd8b08ee4c813be0bb5c02202782c8d0ddf2c2bd5f715a11f3561d0635cb7d5994439495302e4b5936e38054:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_max-password-retry-disabled-maximum-password-retry-constraint-policy-disabled.yaml`](../../pocs/2025/2025_max-password-retry-disabled-maximum-password-retry-constraint-policy-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/max-password-retry-disabled.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.1.1
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
