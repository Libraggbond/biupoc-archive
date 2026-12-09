---
title: 'ec2-sg-ingress: Unrestricted Access on Uncommon EC2 Ports'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ec2-sg-ingress
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-sg-ingress.yaml
biupoc_url: https://poc.biu.life/ti/wU5etducPNVDhydzHk3R_RDT14p4-lVliyQr8HzbHv-M3OqYdiTN2v5XvKK-XVMAv9StGxkkroh3peqhhkc2VayWqUwJxOSi4jtROA
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/security-group-ingress-any.html
- https://docs.aws.amazon.com/config/latest/developerguide/vpc-sg-port-restriction-check.html
- https://support.icompaas.com/support/solutions/articles/62000223597-ensure-security-groups-unrestricted-common-ports
- https://hystax.com/how-to-find-all-aws-security-groups-which-allow-unrestricted-traffic-to-avoid-uncontrol-access/
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-mongod-default-port-27018/
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:f252f4b533dc83e48f0e90c70c9e8df7
---

# ec2-sg-ingress: Unrestricted Access on Uncommon EC2 Ports

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wU5etducPNVDhydzHk3R_RDT14p4-lVliyQr8HzbHv-M3OqYdiTN2v5XvKK-XVMAv9StGxkkroh3peqhhkc2VayWqUwJxOSi4jtROA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ec2-sg-ingress
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon EC2 security groups do not allow unrestricted access (0.0.0.0/0, ::/0) on uncommon ports, protecting against brute force attacks on EC2 instances.

## PoC

```yaml
id: ec2-sg-ingress
info:
  name: Unrestricted Access on Uncommon EC2 Ports
  author: princechaddha
  severity: high
  description: |
    Ensure Amazon EC2 security groups do not allow unrestricted access (0.0.0.0/0, ::/0) on uncommon ports, protecting against brute force attacks on EC2 instances.
  impact: |
    Unrestricted ingress on uncommon ports increases the risk of unauthorized access and potential brute force attacks on EC2 instances.
  remediation: |
    Restrict access to uncommon ports in EC2 security groups, permitting only necessary traffic and implementing stringent access controls.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let SecurityGroup of iterate(template.securitygroups)){
    set("groupid", SecurityGroup)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroups
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws ec2 describe-security-groups --region $region --group-ids $groupid --query 'SecurityGroups[*].IpPermissions[]'

    matchers:
      - type: word
        words:
          - "0.0.0.0/0"
          - "::/0"

    extractors:
      - type: dsl
        dsl:
          - '"Amazon EC2 security group(s) " + groupid + " allows unrestricted inbound traffic"'
# digest: 4b0a00483046022100cf265f6ff9c8ae1872902ab8e14b28c78522c80f63dbdeab7f45acbd65fa55d3022100dffde4ab213ad1cec05be8ea644bd34babfce4c8a98a5d6eacc0943928cb8494:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-sg-ingress-unrestricted-access-on-uncommon-ec2-ports.yaml`](../../pocs/2025/2025_ec2-sg-ingress-unrestricted-access-on-uncommon-ec2-ports.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-sg-ingress.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/security-group-ingress-any.html
- https://docs.aws.amazon.com/config/latest/developerguide/vpc-sg-port-restriction-check.html
- https://support.icompaas.com/support/solutions/articles/62000223597-ensure-security-groups-unrestricted-common-ports
- https://hystax.com/how-to-find-all-aws-security-groups-which-allow-unrestricted-traffic-to-avoid-uncontrol-access/
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-mongod-default-port-27018/
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:f252f4b533dc83e48f0e90c70c9e8df7
