---
title: 'mfa-console-password-disabled: MFA For RAM Users With Console Password - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: 未提取到有效软件名称
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/mfa-console-password-disabled.yaml
biupoc_url: https://poc.biu.life/ti/sXatZoXvKfnxFAeTi-MB_edk-CtSYaTaNNbG5X0m0_0aeQfH9GtaXrNYLbe_u6gYD4eGLEx4EgRnrTaXbkxJfcd1EAzVB2a8G9RhkW3KWwnIr69daOGyv2LuHQ
references:
- https://projectdiscovery.io/blog/alibaba-cloud-nuclei-templates-v10-1-1-2
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
---

# mfa-console-password-disabled: MFA For RAM Users With Console Password - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sXatZoXvKfnxFAeTi-MB_edk-CtSYaTaNNbG5X0m0_0aeQfH9GtaXrNYLbe_u6gYD4eGLEx4EgRnrTaXbkxJfcd1EAzVB2a8G9RhkW3KWwnIr69daOGyv2LuHQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：未提取到有效软件名称
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MFA (Multi-Factor Authentication) for RAM users with console password is currently disabled, meaning users can access the console without requiring a second form of authentication. This configuration reduces security by not enforcing an additional layer of protection beyond the password.

## PoC

```yaml
id: mfa-console-password-disabled

info:
  name: MFA For RAM Users With Console Password - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    MFA (Multi-Factor Authentication) for RAM users with console password is currently disabled, meaning users can access the console without requiring a second form of authentication. This configuration reduces security by not enforcing an additional layer of protection beyond the password.
  reference:
    - https://www.alibabacloud.com/help/en/ram/user-guide/bind-an-mfa-device-to-a-ram-user
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/ram-user-multi-factor-authentication-enabled.html
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,alibaba-ram

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for(let UserName of iterate(template.username)){
    set("user", UserName)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash

    source: |
      aliyun ram ListUsers --region $region

    extractors:
      - type: json
        name: username
        internal: true
        json:
          - '.Users.User[].UserName'

  - engine:
      - sh
      - bash

    source: |
      aliyun ram GetLoginProfile --UserName $user --region $region

    matchers:
      - type: word
        words:
          - '"MFABindRequired": false'

    extractors:
      - type: dsl
        dsl:
          - 'username + "MFA For RAM Users With Console Password is Disabled "'
# digest: 4b0a00483046022100c7afcb5e2dc6dc985fe7cdacc0c4b9df46771b260e4d9c285aebad82f799253f02210085b33d9186b18e92bbb5cb344b1fe586afee9a15e6ff8f3403dbf74815ff6a48:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mfa-console-password-disabled-mfa-for-ram-users-with-console-password-disabled.yaml`](../../pocs/2025/2025_mfa-console-password-disabled-mfa-for-ram-users-with-console-password-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/mfa-console-password-disabled.yaml
- https://projectdiscovery.io/blog/alibaba-cloud-nuclei-templates-v10-1-1-2
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
