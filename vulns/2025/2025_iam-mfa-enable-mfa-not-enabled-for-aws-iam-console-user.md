---
title: 'iam-mfa-enable: MFA not enabled for AWS IAM Console User'
cve: ''
severity: 高危
type: ''
vendor: ''
product: aws iam
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-mfa-enable.yaml
biupoc_url: https://poc.biu.life/ti/PoT2nd-EtVEGLmP43_zunTI0FS6gVkNH2snG7LQpl6ZGVhkEgn8xT7lXSlcqiSzUp0ND54hVqgr3OSJ79FHY-V8LEfK-dTFvZd_Z
references:
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_virtual.html
- https://docs.aws.amazon.com/config/latest/developerguide/mfa-enabled-for-iam-console-access.html
- https://aws.amazon.com/iam/features/mfa/
- https://www.plerion.com/cloud-knowledge-base/ensure-multi-factor-authentication-mfa-is-enabled-for-all-iam-users
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_physical.html
- https://stackoverflow.com/questions/78654085/unable-to-require-and-set-up-iam-users-to-use-mfa
---

# iam-mfa-enable: MFA not enabled for AWS IAM Console User

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PoT2nd-EtVEGLmP43_zunTI0FS6gVkNH2snG7LQpl6ZGVhkEgn8xT7lXSlcqiSzUp0ND54hVqgr3OSJ79FHY-V8LEfK-dTFvZd_Z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：aws iam
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies that Multi-Factor Authentication (MFA) is enabled for all IAM users with console access in AWS

## PoC

```yaml
id: iam-mfa-enable
info:
  name: MFA not enabled for AWS IAM Console User
  author: princechaddha
  severity: high
  description: |
    Verifies that Multi-Factor Authentication (MFA) is enabled for all IAM users with console access in AWS
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/iam/list-mfa-devices.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,iam,aws-cloud-config

flow: |
  code(1)
  for(let UserName of iterate(template.users)){
    set("user", UserName)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws iam list-users --query 'Users[*].UserName'

    extractors:
      - type: json # type of the extractor
        internal: true
        name: users
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws iam list-mfa-devices --user-name $user --query 'MFADevices'

    matchers:
      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - '"MFA is no enabled for IAM User " + user'
# digest: 480a00453043021f73b26c8684f06e39fd82a9a9b41914ff5ba899fdab4b9c1f73d29e3a2bedb002205ee954e980c1f8ffe33918fa4fa1b1e49426260bdaecf2e4d368e5b36bfcb4ce:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iam-mfa-enable-mfa-not-enabled-for-aws-iam-console-user.yaml`](../../pocs/2025/2025_iam-mfa-enable-mfa-not-enabled-for-aws-iam-console-user.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-mfa-enable.yaml
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_virtual.html
- https://docs.aws.amazon.com/config/latest/developerguide/mfa-enabled-for-iam-console-access.html
- https://aws.amazon.com/iam/features/mfa/
- https://www.plerion.com/cloud-knowledge-base/ensure-multi-factor-authentication-mfa-is-enabled-for-all-iam-users
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_physical.html
- https://stackoverflow.com/questions/78654085/unable-to-require-and-set-up-iam-users-to-use-mfa
