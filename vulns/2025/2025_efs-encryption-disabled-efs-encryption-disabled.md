---
title: 'efs-encryption-disabled: EFS Encryption - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: efs
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/efs/efs-encryption-disabled.yaml
biupoc_url: https://poc.biu.life/ti/ExibhjFV6sv-R6NlsMrsnpAn-zXkOvnkFF1S67B0AFCRimyaNoeqe_01RJme5OZ7BNmAGaB_8c9sfyHUYQ
references:
- https://cloud-kb.sentinelone.com/efs-encryption-disabled
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://cloud-kb.sentinelone.com/migration/efs-encryption-using-default-kms-keys
- https://docs.aws.amazon.com/efs/latest/ug/encryption-at-rest.html
- https://www.top-password.com/blog/disable-efs-encrypting-file-system-in-windows/
- https://techcommunity.microsoft.com/discussions/windows11/enable-or-disable-encrypting-file-system-in-windows-11/3049300
- https://medium.com/@daisy.liu_52776/how-to-enable-disable-encrypting-file-system-on-windows-11-10-ec47f0010e88
- https://serverfault.com/questions/301267/disabling-efs-what-to-do-if-there-are-any-encrypted-files
- https://superuser.com/questions/1074693/how-to-disable-encrypting-file-system
---

# efs-encryption-disabled: EFS Encryption - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ExibhjFV6sv-R6NlsMrsnpAn-zXkOvnkFF1S67B0AFCRimyaNoeqe_01RJme5OZ7BNmAGaB_8c9sfyHUYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：efs
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the data available on your Amazon EFS file systems is encrypted at rest in order to meet security and compliance requirements.

## PoC

```yaml
id: efs-encryption-disabled

info:
  name: EFS Encryption - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that the data available on your Amazon EFS file systems is encrypted at rest in order to meet security and compliance requirements.
  impact: |
    Sensitive data transmitted or stored in Redis could be exposed, leading to potential data breaches or unauthorized access.
  remediation: |
    Enable encryption for AWS EFS by configuring encryption at rest in the EFS settings to protect data from unauthorized access.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/ElastiCache/in-transit-and-at-rest-encryption.html
    - https://docs.aws.amazon.com/efs/latest/ug/encryption.html
  tags: cloud,devops,aws,amazon,efs-encryption-disabled,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let FileSystemId of iterate(template.filesystemids)){
    set("filesystemid", FileSystemId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws efs describe-file-systems --region $region --output json --query 'FileSystems[*].FileSystemId'

    extractors:
      - type: json
        name: filesystemids
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash

    source: |
        aws efs describe-file-systems --region $region --file-system-id $filesystemid --query 'FileSystems[*].Encrypted' --output json

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - 'filesystemid + " EFS Encryption is Disabled"'
# digest: 4b0a00483046022100d2125edc6d62626832f2d0740df2cf25b8e216c4dcc9a9408fbf86c76c32c609022100dbe0527c50f30c846242860d05b0b61d82fabbc5830f7878c81301bfa77efaae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_efs-encryption-disabled-efs-encryption-disabled.yaml`](../../pocs/2025/2025_efs-encryption-disabled-efs-encryption-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/efs/efs-encryption-disabled.yaml
- https://cloud-kb.sentinelone.com/efs-encryption-disabled
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://cloud-kb.sentinelone.com/migration/efs-encryption-using-default-kms-keys
- https://docs.aws.amazon.com/efs/latest/ug/encryption-at-rest.html
- https://www.top-password.com/blog/disable-efs-encrypting-file-system-in-windows/
- https://techcommunity.microsoft.com/discussions/windows11/enable-or-disable-encrypting-file-system-in-windows-11/3049300
- https://medium.com/@daisy.liu_52776/how-to-enable-disable-encrypting-file-system-on-windows-11-10-ec47f0010e88
- https://serverfault.com/questions/301267/disabling-efs-what-to-do-if-there-are-any-encrypted-files
- https://superuser.com/questions/1074693/how-to-disable-encrypting-file-system
