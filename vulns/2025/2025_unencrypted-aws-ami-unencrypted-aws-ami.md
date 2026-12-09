---
title: 'unencrypted-aws-ami: Unencrypted AWS AMI'
cve: ''
severity: 高危
type: ''
vendor: ''
product: unencrypted aws ami
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/unencrypted-aws-ami.yaml
biupoc_url: https://poc.biu.life/ti/aVItdFdVz_nPqh-VFW7C3nM0leaIEay_j6kv_O3IDNLmfmUE9BJxbzDUob5Vc-RolJy6UQ7G9co
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/unencrypted-aws-ami.yaml
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIEncryption.html
- https://aws.amazon.com/blogs/security/how-to-quickly-launch-encrypted-ebs-backed-ec2-instances-from-unencrypted-amis/
- https://cloud-kb.sentinelone.com/migration/unencrypted-amis
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/ami-encrypted.html
- https://stackoverflow.com/questions/74287573/building-an-unencrypted-ami-on-aws-with-packer
- https://repost.aws/questions/QUzwWmsB2OQ1O3s2Eiz1BGTA/how-to-copy-an-encrypted-ami-as-an-unencrypted-ami
- https://avd.aquasec.com/misconfig/aws/ec2/encrypted-ami/
---

# unencrypted-aws-ami: Unencrypted AWS AMI

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aVItdFdVz_nPqh-VFW7C3nM0leaIEay_j6kv_O3IDNLmfmUE9BJxbzDUob5Vc-RolJy6UQ7G9co) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：unencrypted aws ami
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon Machine Images (AMIs) are encrypted to meet data-at-rest encryption compliance and protect sensitive data.

## PoC

```yaml
id: unencrypted-aws-ami
info:
  name: Unencrypted AWS AMI
  author: princechaddha
  severity: high
  description: |
    Ensure Amazon Machine Images (AMIs) are encrypted to meet data-at-rest encryption compliance and protect sensitive data.
  impact: |
    Unencrypted AMIs can expose sensitive data to unauthorized access, risking data breaches and non-compliance with data protection regulations.
  remediation: |
    Encrypt your AMIs using AWS managed keys or customer-managed keys in the AWS Key Management Service (KMS) to ensure data security.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIEncryption.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let AmiName of iterate(template.amis)){
    set("ami", AmiName)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-images --region $region --owners self --output json --query 'Images[*].ImageId'

    extractors:
      - type: json
        name: amis
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws ec2 describe-images --region $region --image-ids $ami --query 'Images[*].BlockDeviceMappings[*].Ebs.Encrypted[]'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - 'ami + " AMI is not encrypted"'
# digest: 4b0a00483046022100d2e495129ac87a1763fd07201f3c1e79f4ae175d89c6503f908c6f58e0cc9ef3022100da143e1eb20071e7d49cd28a4d6cadbe006692e7370304cdbf477ea85187dfc9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unencrypted-aws-ami-unencrypted-aws-ami.yaml`](../../pocs/2025/2025_unencrypted-aws-ami-unencrypted-aws-ami.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/unencrypted-aws-ami.yaml
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIEncryption.html
- https://aws.amazon.com/blogs/security/how-to-quickly-launch-encrypted-ebs-backed-ec2-instances-from-unencrypted-amis/
- https://cloud-kb.sentinelone.com/migration/unencrypted-amis
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/ami-encrypted.html
- https://stackoverflow.com/questions/74287573/building-an-unencrypted-ami-on-aws-with-packer
- https://repost.aws/questions/QUzwWmsB2OQ1O3s2Eiz1BGTA/how-to-copy-an-encrypted-ami-as-an-unencrypted-ami
- https://avd.aquasec.com/misconfig/aws/ec2/encrypted-ami/
