---
title: 'iam-ssh-keys-rotation: SSH Key Rotation - 90-Day Policy'
cve: ''
severity: 高危
type: ''
vendor: ''
product: iam ssh keys rotation
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-ssh-keys-rotation.yaml
biupoc_url: https://poc.biu.life/ti/uFCdhcHEVDMwt4DXx4-pLeVrP3EAhSRzmG2K9BfGzS-jgPtsNbd6HWlwDvihKHM0zBWntmSqf8KvW2hJjyXGSabbe84uhLrEGSA
references:
- https://docs.datadoghq.com/security/default_rules/def-000-2w4/
- https://www.binadox.com/blog/binadox-article-ssh-public-keys-rotated-90-days/
- https://orca.security/resources/blog/ssh-public-key-rotation-90-days/
- https://docs.aws.amazon.com/config/latest/developerguide/access-keys-rotated.html
- https://www.binadox.com/blog/binadox-article-ssh-public-keys-rotated-30-days/
- https://aws.amazon.com/blogs/security/practical-steps-to-minimize-key-exposure-using-aws-security-services/
- https://docs.aws.amazon.com/transfer/latest/userguide/keyrotation.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/access-keys-rotated-90-days.html
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:eac7dffb1e4bf37ac60384a3ae553903
---

# iam-ssh-keys-rotation: SSH Key Rotation - 90-Day Policy

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uFCdhcHEVDMwt4DXx4-pLeVrP3EAhSRzmG2K9BfGzS-jgPtsNbd6HWlwDvihKHM0zBWntmSqf8KvW2hJjyXGSabbe84uhLrEGSA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：iam ssh keys rotation
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies that IAM SSH public keys are rotated every 90 days, enhancing security and preventing unauthorized access to AWS CodeCommit repositories

## PoC

```yaml
id: iam-ssh-keys-rotation
info:
  name: SSH Key Rotation - 90-Day Policy
  author: princechaddha
  severity: high
  description: |
    Verifies that IAM SSH public keys are rotated every 90 days, enhancing security and preventing unauthorized access to AWS CodeCommit repositories
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/iam/list-ssh-public-keys.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,iam,ssh,aws-cloud-config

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
         aws iam list-ssh-public-keys --user-name $user | jq -r '.SSHPublicKeys[] | select(.UploadDate | fromdateiso8601 < (now - (90 * 86400))) | .SSHPublicKeyId'

    extractors:
      - type: regex # type of the extractor
        name: accesskey
        internal: true
        regex:
          - '^AP.*'

      - type: dsl
        dsl:
          - '"The SSH Public Key " + accesskey +" is older than 90 days"'
# digest: 4a0a004730450221008e725b347dbe75b49ef09c2106a669f9299cca4a153694ee0d071d16131196b6022049fe3c78c09fb8ea6d6c4c50e592fb0e9e5fc00d42129e8ab5c41ffcd95c9fbf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iam-ssh-keys-rotation-ssh-key-rotation-90-day-policy.yaml`](../../pocs/2025/2025_iam-ssh-keys-rotation-ssh-key-rotation-90-day-policy.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-ssh-keys-rotation.yaml
- https://docs.datadoghq.com/security/default_rules/def-000-2w4/
- https://www.binadox.com/blog/binadox-article-ssh-public-keys-rotated-90-days/
- https://orca.security/resources/blog/ssh-public-key-rotation-90-days/
- https://docs.aws.amazon.com/config/latest/developerguide/access-keys-rotated.html
- https://www.binadox.com/blog/binadox-article-ssh-public-keys-rotated-30-days/
- https://aws.amazon.com/blogs/security/practical-steps-to-minimize-key-exposure-using-aws-security-services/
- https://docs.aws.amazon.com/transfer/latest/userguide/keyrotation.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/access-keys-rotated-90-days.html
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:eac7dffb1e4bf37ac60384a3ae553903
