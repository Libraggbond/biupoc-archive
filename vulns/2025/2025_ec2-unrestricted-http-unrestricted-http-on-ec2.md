---
title: 'ec2-unrestricted-http: Unrestricted HTTP on EC2'
cve: ''
severity: 高危
type: ''
vendor: ''
product: EC2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-http.yaml
biupoc_url: https://poc.biu.life/ti/2w4j_TSrfw0rZyIP4RPpJVZjB0zUCa0qaDMtMb4-mNBrUl8sNK91FxVIqr6OeMnN715ia6OAJ-MVxzOBuls
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-http-access.html
- https://repost.aws/knowledge-center/connect-http-https-ec2
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html
- https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/security-group-ingress-any.html
- https://www.wiz.io/academy/cloud-security/aws-security-groups-best-practices
- https://hystax.com/how-to-find-all-aws-security-groups-which-allow-unrestricted-traffic-to-avoid-uncontrol-access/
---

# ec2-unrestricted-http: Unrestricted HTTP on EC2

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2w4j_TSrfw0rZyIP4RPpJVZjB0zUCa0qaDMtMb4-mNBrUl8sNK91FxVIqr6OeMnN715ia6OAJ-MVxzOBuls) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EC2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for inbound rules in EC2 security groups allowing unrestricted access (0.0.0.0/0) to TCP port 80, increasing exposure to potential breaches.

## PoC

```yaml
id: ec2-unrestricted-http
info:
  name: Unrestricted HTTP on EC2
  author: princechaddha
  severity: critical
  description: |
    Checks for inbound rules in EC2 security groups allowing unrestricted access (0.0.0.0/0) to TCP port 80, increasing exposure to potential breaches.
  impact: |
    Unrestricted access to TCP port 80 can lead to unauthorized data exposure and increases the risk of security breaches.
  remediation: |
    Restrict inbound traffic on TCP port 80 to only necessary IP addresses, adhering to the principle of least privilege.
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
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=80 Name=ip-permission.to-port,Values=80 Name=ip-permission.cidr,Values='0.0.0.0/0' --query 'SecurityGroups[*].GroupId' --output json

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 80"'
# digest: 4a0a004730450221009f14fce67c7ed1c87516a472bd9ff6c86384a90af8fd5fef53ba4705ae402c3802205278dc94d1553c98e35dbf3f51b6eac6b8036c1379d6d6bcdeb2702b7e195c82:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-http-unrestricted-http-on-ec2.yaml`](../../pocs/2025/2025_ec2-unrestricted-http-unrestricted-http-on-ec2.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-http.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-http-access.html
- https://repost.aws/knowledge-center/connect-http-https-ec2
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html
- https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/security-group-ingress-any.html
- https://www.wiz.io/academy/cloud-security/aws-security-groups-best-practices
- https://hystax.com/how-to-find-all-aws-security-groups-which-allow-unrestricted-traffic-to-avoid-uncontrol-access/
