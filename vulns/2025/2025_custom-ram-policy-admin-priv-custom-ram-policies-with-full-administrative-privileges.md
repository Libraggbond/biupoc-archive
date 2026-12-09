---
title: 'custom-ram-policy-admin-priv: Custom RAM Policies With Full Administrative Privileges'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Custom RAM Policies
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/custom-ram-policy-admin-priv.yaml
biupoc_url: https://poc.biu.life/ti/35hq0O8Fsx2x0HiDJ1eqcE9ggxkuj3tDQoK0_yxrPH10F0AcaEfwdH0IWWCOurCB27v0bRMTGuoSLVZfU9vZd-wihbxyqTqRLQJXev3SpZiJs-8IzjjNfD5N3uZxwj4mn94t7w
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
---

# custom-ram-policy-admin-priv: Custom RAM Policies With Full Administrative Privileges

> 数据来源：[BiuPoC](https://poc.biu.life/ti/35hq0O8Fsx2x0HiDJ1eqcE9ggxkuj3tDQoK0_yxrPH10F0AcaEfwdH0IWWCOurCB27v0bRMTGuoSLVZfU9vZd-wihbxyqTqRLQJXev3SpZiJs-8IzjjNfD5N3uZxwj4mn94t7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Custom RAM Policies
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Alibaba Cloud Custom RAM policies with full administrative privileges grant users or groups unrestricted access to all resources and actions within the cloud environment.

## PoC

```yaml
id: custom-ram-policy-admin-priv

info:
  name: Custom RAM Policies With Full Administrative Privileges
  author: DhiyaneshDK
  severity: high
  description: |
    The Alibaba Cloud Custom RAM policies with full administrative privileges grant users or groups unrestricted access to all resources and actions within the cloud environment.
  reference:
    - https://www.alibabacloud.com/help/en/ram/user-guide/create-a-custom-policy
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/policies-with-full-administrative-privileges.html
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,alibaba-ram

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for(let PolicyName of iterate(template.policyname)){
    set("policy", PolicyName)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash

    source: |
      aliyun ram ListPolicies --PolicyType Custom --region $region

    extractors:
      - type: json
        name: policyname
        internal: true
        json:
          - '.Policies.Policy[].PolicyName'

  - engine:
      - sh
      - bash

    source: |
      aliyun ram GetPolicy --PolicyName $policyname --PolicyType Custom --region $region


    matchers:
      - type: word
        words:
          - '"Effect\":\"Allow\'
          - '\"Action\":\"*\"'
          - '\"Resource\":\"*\"'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'policy + " custom RAM Policy allow Full Administrative Privileges "'
# digest: 4a0a0047304502204cbc305a46f0716c1d9cde8d2e7eb3267ea7b1d03724236860e6bbb6e75ce077022100c4f3830e4b2e5d3f63b7f68d5fbd35792e74fb3f0faebb0f9b05877ff71dfb21:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_custom-ram-policy-admin-priv-custom-ram-policies-with-full-administrative-privileges.yaml`](../../pocs/2025/2025_custom-ram-policy-admin-priv-custom-ram-policies-with-full-administrative-privileges.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/custom-ram-policy-admin-priv.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
