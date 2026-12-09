---
title: 'ec2-unrestricted-telnet: Restrict EC2 Telnet Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: EC2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-telnet.yaml
biupoc_url: https://poc.biu.life/ti/yu-0qpwfzBPCQCJ34je5_KDm-WN7K4W640Zo8erFmPJBZh7699nQrb5Z6bPGLeWkShIZQFI83zyvlerqA4LjGhxu
references:
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-telnet-port-23/
- https://support.icompaas.com/support/solutions/articles/62000233790-ensure-no-ec2-instances-allow-ingress-from-the-internet-to-tcp-port-23-telnet-
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://hub.prowler.com/check/ec2_instance_port_telnet_exposed_to_internet
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/security-group-ingress-any.html
- https://docs.datadoghq.com/security/default_rules/def-000-91j/
- https://mygit.osfipin.com/release/152181209
---

# ec2-unrestricted-telnet: Restrict EC2 Telnet Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yu-0qpwfzBPCQCJ34je5_KDm-WN7K4W640Zo8erFmPJBZh7699nQrb5Z6bPGLeWkShIZQFI83zyvlerqA4LjGhxu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EC2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for unrestricted inbound Telnet access (TCP port 23) in Amazon EC2 security groups, highlighting potential security risks.

## PoC

```yaml
id: ec2-unrestricted-telnet
info:
  name: Restrict EC2 Telnet Access
  author: princechaddha
  severity: critical
  description: |
    Checks for unrestricted inbound Telnet access (TCP port 23) in Amazon EC2 security groups, highlighting potential security risks.
  impact: |
    Unrestricted Telnet access can expose EC2 instances to unauthorized access and potential security breaches.
  remediation: |
    Restrict inbound Telnet access by updating EC2 security group rules to allow only trusted IP ranges or disabling Telnet if not required.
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
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=23 Name=ip-permission.to-port,Values=23 Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 23"'
# digest: 4a0a00473045022100ef17451433471bd35263e1eb314c2a1c6e85ed124c2e62659576272b21ecd78e02206b57de436186c1d141bd7d5bf3479fdbcc8a7273b0057d9349f9f3f3e4b6f5be:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-telnet-restrict-ec2-telnet-access.yaml`](../../pocs/2025/2025_ec2-unrestricted-telnet-restrict-ec2-telnet-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-telnet.yaml
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-telnet-port-23/
- https://support.icompaas.com/support/solutions/articles/62000233790-ensure-no-ec2-instances-allow-ingress-from-the-internet-to-tcp-port-23-telnet-
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://hub.prowler.com/check/ec2_instance_port_telnet_exposed_to_internet
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/security-group-ingress-any.html
- https://docs.datadoghq.com/security/default_rules/def-000-91j/
- https://mygit.osfipin.com/release/152181209
