---
title: 'ec2-unrestricted-ftp: Restrict EC2 FTP Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ec2-unrestricted-ftp
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-ftp.yaml
biupoc_url: https://poc.biu.life/ti/0KSp6Hw9KCXxC7cLhBw3CpJqFAKgRivGcXq15e5g5OegOIFApH-NNrtzRkOmuksx559eaH-hnqMiYjeXMuGa
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-ftp-access.html
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/ec2/open-ftp.md
- https://mygit.osfipin.com/release/152181209
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-ftp-open
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://www.cloudconformity.com/knowledge-base/aws/EC2/unrestricted-ftp-access.html
---

# ec2-unrestricted-ftp: Restrict EC2 FTP Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0KSp6Hw9KCXxC7cLhBw3CpJqFAKgRivGcXq15e5g5OegOIFApH-NNrtzRkOmuksx559eaH-hnqMiYjeXMuGa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ec2-unrestricted-ftp
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon EC2 security groups disallow unrestricted inbound FTP access on TCP ports 20 and 21 to prevent brute force attacks.

## PoC

```yaml
id: ec2-unrestricted-ftp
info:
  name: Restrict EC2 FTP Access
  author: princechaddha
  severity: critical
  description: |
    Ensure Amazon EC2 security groups disallow unrestricted inbound FTP access on TCP ports 20 and 21 to prevent brute force attacks.
  impact: |
    Unrestricted FTP access can expose EC2 instances to unauthorized access and brute force attacks, compromising security.
  remediation: |
    Restrict inbound access on TCP ports 20 and 21 for EC2 security groups to known IPs or remove the rules if FTP is not required.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-network-security.html#security-group-rules
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config

variables:
  region: "us-east-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=20,21 Name=ip-permission.to-port,Values=20,21 Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 20 or 21"'
# digest: 4b0a0048304602210099cdfad1028ecd96b255e64daac8277a337b818477a9657029246e6bef352cbc022100fe7cd54009ac03eb7d34820acbcec4894d9c77ccffeefb02733dce108a7b567b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-ftp-restrict-ec2-ftp-access.yaml`](../../pocs/2025/2025_ec2-unrestricted-ftp-restrict-ec2-ftp-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-ftp.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-ftp-access.html
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/ec2/open-ftp.md
- https://mygit.osfipin.com/release/152181209
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-ftp-open
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://www.cloudconformity.com/knowledge-base/aws/EC2/unrestricted-ftp-access.html
