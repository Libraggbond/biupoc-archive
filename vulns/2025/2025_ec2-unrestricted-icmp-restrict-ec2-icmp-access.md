---
title: 'ec2-unrestricted-icmp: Restrict EC2 ICMP Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ec2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-icmp.yaml
biupoc_url: https://poc.biu.life/ti/KRoKNGq3PvY8rJp8oZIvsAmw1R0isGWNok_JsFdtAzLvvKEG5G8jARLzFEqhcHa1SBPreDOgloRPsJfejB1_jjwq
references:
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html
- https://serverfault.com/questions/1053386/why-have-aws-decided-to-block-icmp-by-default-on-new-ec2-machines
- https://repost.aws/questions/QUGtCsZ8_mRgm-vzQhO_-6wg/how-to-restrict-client-machines-to-ping-ec2-instances
- https://stackoverflow.com/questions/69306944/how-can-i-create-a-security-rule-to-limit-the-source-of-a-ping-request
- https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html
- https://www.detectx.com.au/category/aws/
- https://mygit.osfipin.com/release/152181209
- https://docs.aws.amazon.com/controltower/latest/controlreference/ec2-rules.html
- https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html
- https://noelalvarez.net/terraform-ec2-security-group-icmp-rule/
---

# ec2-unrestricted-icmp: Restrict EC2 ICMP Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KRoKNGq3PvY8rJp8oZIvsAmw1R0isGWNok_JsFdtAzLvvKEG5G8jARLzFEqhcHa1SBPreDOgloRPsJfejB1_jjwq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ec2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for Amazon EC2 security groups with inbound rules allowing unrestricted ICMP access. Advises restricting ICMP to trusted IPs to uphold the Principle of Least Privilege and minimize the attack surface.

## PoC

```yaml
id: ec2-unrestricted-icmp
info:
  name: Restrict EC2 ICMP Access
  author: princechaddha
  severity: critical
  description: |
    Checks for Amazon EC2 security groups with inbound rules allowing unrestricted ICMP access. Advises restricting ICMP to trusted IPs to uphold the Principle of Least Privilege and minimize the attack surface.
  impact: |
    Unrestricted ICMP can be used for network reconnaissance and Distributed Denial of Service (DDoS) attacks, posing a significant security risk.
  remediation: |
    Modify EC2 security group rules to limit ICMP access to necessary, trusted IP addresses/ranges only.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config


variables:
  region: "us-east-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.protocol,Values=icmp Name=ip-permission.cidr,Values='0.0.0.0/0' --query 'SecurityGroups[*].GroupId' --output json

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted ICMP access (0.0.0.0/0 or ::/0)"'
# digest: 4b0a0048304602210081b6640577e33b335b847c969389b50cce22ac3e4b1b42cc17f71705c959ace10221008d038298ed0c8a97594be0d3540fefc385628c9a6f13d841c3bb3e7b88fce356:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-icmp-restrict-ec2-icmp-access.yaml`](../../pocs/2025/2025_ec2-unrestricted-icmp-restrict-ec2-icmp-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-icmp.yaml
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html
- https://serverfault.com/questions/1053386/why-have-aws-decided-to-block-icmp-by-default-on-new-ec2-machines
- https://repost.aws/questions/QUGtCsZ8_mRgm-vzQhO_-6wg/how-to-restrict-client-machines-to-ping-ec2-instances
- https://stackoverflow.com/questions/69306944/how-can-i-create-a-security-rule-to-limit-the-source-of-a-ping-request
- https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html
- https://www.detectx.com.au/category/aws/
- https://mygit.osfipin.com/release/152181209
- https://docs.aws.amazon.com/controltower/latest/controlreference/ec2-rules.html
- https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html
- https://noelalvarez.net/terraform-ec2-security-group-icmp-rule/
