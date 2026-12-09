---
title: 'password-policy-expiration-unconfigured: RAM Password Policy Expiration - Unconfigured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: RAM Password Policy Expiration
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-expiration-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/fDFk6mbAssLo4Va_S693k6Ky_3TziwJKfYnnVK-ijUySqAX3EHYPmAsvyMDGRS3nDA-ydr8w1aPjDPFYFvjANNamPa7EX2xS6bUPcmFtnoqx3vdgmRc
references:
- https://projectdiscovery.io/blog/alibaba-cloud-nuclei-templates-v10-1-1-2
- https://github.com/projectdiscovery/nuclei-templates
- https://www.alibabacloud.com/help/en/ram/user-guide/configure-a-password-policy-for-ram-users
- https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/require-password-expiration-policy.html
---

# password-policy-expiration-unconfigured: RAM Password Policy Expiration - Unconfigured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fDFk6mbAssLo4Va_S693k6Ky_3TziwJKfYnnVK-ijUySqAX3EHYPmAsvyMDGRS3nDA-ydr8w1aPjDPFYFvjANNamPa7EX2xS6bUPcmFtnoqx3vdgmRc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：RAM Password Policy Expiration
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Alibaba Cloud RAM Password Policy is unconfigured, leaving user accounts vulnerable to weak or expired passwords. This lack of a configured policy may lead to potential unauthorized access due to weak password management.

## PoC

```yaml
id: password-policy-expiration-unconfigured

info:
  name: RAM Password Policy Expiration - Unconfigured
  author: DhiyaneshDK
  severity: medium
  description: |
    The Alibaba Cloud RAM Password Policy is unconfigured, leaving user accounts vulnerable to weak or expired passwords. This lack of a configured policy may lead to potential unauthorized access due to weak password management.
  reference:
    - https://www.alibabacloud.com/help/en/ram/user-guide/configure-a-password-policy-for-ram-users
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/require-password-expiration-policy.html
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
          - '"MaxPasswordAge":\s*(9[1-9]|[1-9][0-9]{2,})'  # Matches values greater than 90

      - type: regex
        regex:
          - '"MaxPasswordAge":\s*(0|[1-9][0-9]?)'  # Excludes values between 0 and 90

    extractors:
      - type: dsl
        dsl:
          - '"RAM Password Policy Expiration is Greater than 90 Days "'
# digest: 490a0046304402207549bde74799cf714c472d8f8730a35eaa38a938692866df1904d0bd21ef7687022034a74ab5e9e73f0cf753ba6c4aaa75c4ec50913741389f2f63b7dcfdd63a2fc3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-policy-expiration-unconfigured-ram-password-policy-expiration-unconfigured.yaml`](../../pocs/2025/2025_password-policy-expiration-unconfigured-ram-password-policy-expiration-unconfigured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ram/password-policy-expiration-unconfigured.yaml
- https://projectdiscovery.io/blog/alibaba-cloud-nuclei-templates-v10-1-1-2
- https://github.com/projectdiscovery/nuclei-templates
- https://www.alibabacloud.com/help/en/ram/user-guide/configure-a-password-policy-for-ram-users
- https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RAM/require-password-expiration-policy.html
