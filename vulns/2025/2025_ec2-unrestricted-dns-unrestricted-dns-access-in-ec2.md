---
title: 'ec2-unrestricted-dns: Unrestricted DNS Access in EC2'
cve: ''
severity: 高危
type: ''
vendor: ''
product: EC2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-dns.yaml
biupoc_url: https://poc.biu.life/ti/x_1qbv7BZJzyBzLkZFJcn-6Oycldmd_JuWACW1g5x22MqCOu6jvyjExLrR4XmZAktAcryVxYM5YEib-8HMXwi64EtA
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-dns-access.html
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-dns-port-53/
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/ec2/open-dns.md
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-dns-open
- https://mygit.osfipin.com/release/152181209
- https://www.detectx.com.au/category/aws/
---

# ec2-unrestricted-dns: Unrestricted DNS Access in EC2

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x_1qbv7BZJzyBzLkZFJcn-6Oycldmd_JuWACW1g5x22MqCOu6jvyjExLrR4XmZAktAcryVxYM5YEib-8HMXwi64EtA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EC2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for inbound rules in Amazon EC2 security groups that allow unrestricted access (0.0.0.0/0 or ::/0) on TCP/UDP port 53, which can expose DNS servers to potential attacks.

## PoC

```yaml
id: ec2-unrestricted-dns
info:
  name: Unrestricted DNS Access in EC2
  author: princechaddha
  severity: critical
  description: |
    Checks for inbound rules in Amazon EC2 security groups that allow unrestricted access (0.0.0.0/0 or ::/0) on TCP/UDP port 53, which can expose DNS servers to potential attacks.
  impact: |
    Allowing unrestricted access to DNS services can lead to DNS spoofing, DDoS attacks, and unauthorized access to internal networks.
  remediation: |
    Restrict the inbound rules for TCP/UDP port 53 in EC2 security groups to known, trusted IPs only. Ensure security group rules are tightly controlled and monitored.
  reference:
    - https://docs.aws.amazon.com/vpc/latest/userguide/VPC_SecurityGroups.html#SecurityGroupRules
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config

variables:
  region: "us-east-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=53 Name=ip-permission.to-port,Values=53 Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 53"'
# digest: 4b0a004830460221008233370a72ac39d30f1ee1f45b7463c5c185e4dc358c70084bab7c8666bc7c9f022100bb44c563dde300e18db8520fe30bc8e0b61b66002a09f78c3d8dee78042eaf81:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-dns-unrestricted-dns-access-in-ec2.yaml`](../../pocs/2025/2025_ec2-unrestricted-dns-unrestricted-dns-access-in-ec2.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-dns.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-dns-access.html
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-dns-port-53/
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/ec2/open-dns.md
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-dns-open
- https://mygit.osfipin.com/release/152181209
- https://www.detectx.com.au/category/aws/
