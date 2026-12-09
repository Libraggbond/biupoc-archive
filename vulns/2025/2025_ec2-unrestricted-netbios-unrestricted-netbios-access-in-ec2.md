---
title: 'ec2-unrestricted-netbios: Unrestricted NetBIOS Access in EC2'
cve: ''
severity: 高危
type: ''
vendor: ''
product: EC2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-netbios.yaml
biupoc_url: https://poc.biu.life/ti/ppvjR-dYpjyjBj01-d0nbCZnZdwZCsmtKe41NjbnqQauoCR0tM1POJeqUKAMEEZzLrPj1I4QCEOlZkSozNZdtbE_49sBIPRz8e9u
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-netbios-access.html
- https://www.binadox.com/blog/binadox-article-unrestricted-netbios-access/
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-netbios-open
- https://www.cloudanix.com/blog/top-13-aws-ec2-misconfigurations-to-avoid-in-2022
- https://www.cloudanix.com/misconfig/aws/ec2monitoring
---

# ec2-unrestricted-netbios: Unrestricted NetBIOS Access in EC2

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ppvjR-dYpjyjBj01-d0nbCZnZdwZCsmtKe41NjbnqQauoCR0tM1POJeqUKAMEEZzLrPj1I4QCEOlZkSozNZdtbE_49sBIPRz8e9u) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EC2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for inbound rules in Amazon EC2 security groups that allow unrestricted access on TCP port 139 and UDP ports 137 and 138, increasing the risk of unauthorized access and potential security breaches.

## PoC

```yaml
id: ec2-unrestricted-netbios
info:
  name: Unrestricted NetBIOS Access in EC2
  author: princechaddha
  severity: critical
  description: |
    Checks for inbound rules in Amazon EC2 security groups that allow unrestricted access on TCP port 139 and UDP ports 137 and 138, increasing the risk of unauthorized access and potential security breaches.
  impact: |
    Unrestricted NetBIOS access can expose EC2 instances to network-based attacks, compromising data integrity and system availability.
  remediation: |
    Restrict access to TCP port 139 and UDP ports 137 and 138 in EC2 security groups. Implement strict access control based on the principle of least privilege.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config

variables:
  region: "us-east-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=137,138,139 Name=ip-permission.to-port,Values=137,138,139 Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on ports 137, 138 or 139"'
# digest: 4b0a00483046022100eae08d946dc072c42350af6ef99350341c936a1f0b7acfe51951af6bb3047c05022100d2936d542ba5d4fc766b72b853655cc70d112850dfc87e1d9f185e5da5889140:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-netbios-unrestricted-netbios-access-in-ec2.yaml`](../../pocs/2025/2025_ec2-unrestricted-netbios-unrestricted-netbios-access-in-ec2.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-netbios.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-netbios-access.html
- https://www.binadox.com/blog/binadox-article-unrestricted-netbios-access/
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-netbios-open
- https://www.cloudanix.com/blog/top-13-aws-ec2-misconfigurations-to-avoid-in-2022
- https://www.cloudanix.com/misconfig/aws/ec2monitoring
