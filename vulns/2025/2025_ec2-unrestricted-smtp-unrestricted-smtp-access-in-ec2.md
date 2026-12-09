---
title: 'ec2-unrestricted-smtp: Unrestricted SMTP Access in EC2'
cve: ''
severity: 高危
type: ''
vendor: ''
product: EC2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-smtp.yaml
biupoc_url: https://poc.biu.life/ti/oreWeQ9MZzTbLCc5-BiaAq6BUvmT1aj1Yec371F4Gbalw_35NrsPaTxX_m4caduLqH7yXgBAU7EqSLY1XwoqXjekaxFV
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-smtp-access.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-smtp.yaml
- https://github.com/madhuakula/security-remediation-guides/blob/master/en/aws/ec2/open-smtp.md
- https://repost.aws/knowledge-center/ec2-port-25-throttle
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
---

# ec2-unrestricted-smtp: Unrestricted SMTP Access in EC2

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oreWeQ9MZzTbLCc5-BiaAq6BUvmT1aj1Yec371F4Gbalw_35NrsPaTxX_m4caduLqH7yXgBAU7EqSLY1XwoqXjekaxFV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EC2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identifies unrestricted inbound access on TCP port 25 for EC2 security groups, which increases the risk of SMTP-related attacks.

## PoC

```yaml
id: ec2-unrestricted-smtp
info:
  name: Unrestricted SMTP Access in EC2
  author: princechaddha
  severity: critical
  description: |
    Identifies unrestricted inbound access on TCP port 25 for EC2 security groups, which increases the risk of SMTP-related attacks.
  impact: |
    Allowing unrestricted SMTP access can lead to spamming, mail relay abuse, and potentially compromise mail servers.
  remediation: |
    Restrict TCP port 25 access to known, necessary IP addresses only. Avoid using 0.0.0.0/0 or ::/0 in security group rules.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/authorizing-access-to-an-instance.html
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config

variables:
  region: "us-east-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=25 Name=ip-permission.to-port,Values=25 Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 25"'
# digest: 490a0046304402203bfae3cd9ef508cefed1bc32dd02dfc1175acd449fd1ba9bf16d82338cc2f3110220134c0b49bd49e77281b4011b48739cc645fc2223c80eace3af80ea52fe36f24e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-smtp-unrestricted-smtp-access-in-ec2.yaml`](../../pocs/2025/2025_ec2-unrestricted-smtp-unrestricted-smtp-access-in-ec2.yaml)


## 参考链接

- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-smtp-access.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-smtp.yaml
- https://github.com/madhuakula/security-remediation-guides/blob/master/en/aws/ec2/open-smtp.md
- https://repost.aws/knowledge-center/ec2-port-25-throttle
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
