---
title: 'ec2-unrestricted-rdp: Restrict EC2 RDP Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ec2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-rdp.yaml
biupoc_url: https://poc.biu.life/ti/X5CjcqHFqW3bVQx-mGQa3Ddu0WvAsdleyRt597q6V7tEIjR5WxSyIGOq-gxRX-TU3GF_qo0vbgILAJV9c_Yl
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-rdp-access.html
- https://goteleport.com/learn/ec2-rdp-secure-access-guide/
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-rdp-open
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-rdp-port-3389/
- https://hub.prowler.com/check/ec2_instance_port_rdp_exposed_to_internet
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-rdp.html
- https://www.detectx.com.au/category/aws/
---

# ec2-unrestricted-rdp: Restrict EC2 RDP Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X5CjcqHFqW3bVQx-mGQa3Ddu0WvAsdleyRt597q6V7tEIjR5WxSyIGOq-gxRX-TU3GF_qo0vbgILAJV9c_Yl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ec2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Check Amazon EC2 security groups for inbound rules that allow unrestricted RDP access and restrict access to trusted IPs.

## PoC

```yaml
id: ec2-unrestricted-rdp
info:
  name: Restrict EC2 RDP Access
  author: princechaddha
  severity: high
  description: |
    Check Amazon EC2 security groups for inbound rules that allow unrestricted RDP access and restrict access to trusted IPs.
  impact: |
    Unrestricted RDP access increases the risk of unauthorized access and potential breaches.
  remediation: |
    Modify the EC2 security group rules to limit RDP access (TCP 3389) to known, trusted IP addresses or ranges.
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
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=3389 Name=ip-permission.to-port,Values=3389 Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 3389"'
# digest: 4a0a00473045022100f22a08d9a7d111723906569b284c8695329fabcceab2180658c1a259e7bd07e10220759466bf48b3e77ef1a7364acbcba133e36f201961bacf875abafbc0c9279f73:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-rdp-restrict-ec2-rdp-access.yaml`](../../pocs/2025/2025_ec2-unrestricted-rdp-restrict-ec2-rdp-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-rdp.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-rdp-access.html
- https://goteleport.com/learn/ec2-rdp-secure-access-guide/
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-rdp-open
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-rdp-port-3389/
- https://hub.prowler.com/check/ec2_instance_port_rdp_exposed_to_internet
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-rdp.html
- https://www.detectx.com.au/category/aws/
