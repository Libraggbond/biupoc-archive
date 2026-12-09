---
title: 'ebs-encryption-disabled: EBS Encryption - Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: EBS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ebs/ebs-encryption-disabled.yaml
biupoc_url: https://poc.biu.life/ti/KsCK5-Hq_FIUxo4JQFvWnaFhahyH2XsNNoP5YFgjtiQCdmfs9qs87XbmSxh8cgQf2BAo_OcawAgWXck4bg
references:
- https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DisableEbsEncryptionByDefault.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-ebs-default-encryption-is-enabled
- https://www.elastic.co/guide/en/security/8.19/aws-ec2-encryption-disabled.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/ebs_volume_encryption_disabled/
- https://docs.alphasoc.com/detections_and_findings/alphasoc_detections/aws_ebs_encryption_disabled/
- https://www.plerion.com/cloud-knowledge-base/ensure-ebs-volume-encryption-is-enabled-in-all-regions
- https://awscli.amazonaws.com/v2/documentation/api/2.8.7/reference/ec2/enable-ebs-encryption-by-default.html
- https://detection.fyi/sigmahq/sigma/cloud/aws/cloudtrail/aws_ec2_disable_encryption/
---

# ebs-encryption-disabled: EBS Encryption - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KsCK5-Hq_FIUxo4JQFvWnaFhahyH2XsNNoP5YFgjtiQCdmfs9qs87XbmSxh8cgQf2BAo_OcawAgWXck4bg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EBS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all your Amazon Elastic Block Store (EBS) volumes are encrypted in order to meet security and compliance requirements. With encryption enabled, your EBS volumes can hold sensitive, confidential, and critical data.

## PoC

```yaml
id: ebs-encryption-disabled

info:
  name: EBS Encryption - Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    Ensure that all your Amazon Elastic Block Store (EBS) volumes are encrypted in order to meet security and compliance requirements. With encryption enabled, your EBS volumes can hold sensitive, confidential, and critical data.
  impact: |
    Disabling AWS EBS encryption exposes sensitive data to unauthorized access, increasing the risk of data breaches and compliance violations.
  remediation: |
    Enable encryption for all existing EBS volumes and ensure that all new volumes created are configured to use encryption by default. Additionally, update any snapshots to be encrypted and use AWS Key Management Service (KMS) to manage encryption keys securely.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/EBS/ebs-encrypted.html
    - http://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EBSEncryption.html
  tags: cloud,devops,aws,amazon,ebs,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let VolumesVolumeId of iterate(template.volumes)){
    set("volume", VolumesVolumeId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash

    source: |
      aws ec2 describe-volumes --region $region --query 'Volumes[*].VolumeId'  --output json

    extractors:
      - type: json
        name: volumes
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash

    source: |
        aws ec2 describe-volumes --region $region --volume-ids $volume --query 'Volumes[*].Encrypted' --output text

    matchers:
      - type: word
        words:
          - "False"

    extractors:
      - type: dsl
        dsl:
          - '"EBS Encryption  " + volumes + " is Disabled"'
# digest: 4b0a00483046022100c4371ccc8806720325f44b12c4aaa32e36e59e597932144b8ef05336045bc75f022100b28b86b707ddf220502ef18cdac5a203c14ac7675737101b785fbb923b34d7a4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ebs-encryption-disabled-ebs-encryption-disabled.yaml`](../../pocs/2025/2025_ebs-encryption-disabled-ebs-encryption-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ebs/ebs-encryption-disabled.yaml
- https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DisableEbsEncryptionByDefault.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-ebs-default-encryption-is-enabled
- https://www.elastic.co/guide/en/security/8.19/aws-ec2-encryption-disabled.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/ebs_volume_encryption_disabled/
- https://docs.alphasoc.com/detections_and_findings/alphasoc_detections/aws_ebs_encryption_disabled/
- https://www.plerion.com/cloud-knowledge-base/ensure-ebs-volume-encryption-is-enabled-in-all-regions
- https://awscli.amazonaws.com/v2/documentation/api/2.8.7/reference/ec2/enable-ebs-encryption-by-default.html
- https://detection.fyi/sigmahq/sigma/cloud/aws/cloudtrail/aws_ec2_disable_encryption/
