---
title: 'ec2-unrestricted-ssh: Unrestricted SSH Access in EC2'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ec2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-ssh.yaml
biupoc_url: https://poc.biu.life/ti/nyeIJF8oCqf7oSKnTesU4luhsG9PN5mn67f38wPhdBbLT6K_0WoDpK2PkEHfjZrjqDMoAgsen0QQcFO7iThhm0o85w
references:
- https://repost.aws/articles/ARVnhluhwQRgqejD5zA6NvyA/detecting-ec2-instances-exposed-to-unrestricted-ssh-access
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-ssh-access.html
- https://docs.aws.amazon.com/config/latest/developerguide/restricted-ssh.html
- https://www.cloudconformity.com/conformity-rules/EC2/unrestricted-ssh-access.html
- https://hub.prowler.com/check/ec2_instance_port_ssh_exposed_to_internet
- https://www.sysdig.com/blog/aws-secure-ssh-ec2-threats
- https://superuser.com/questions/907310/restricting-ssh-access-to-amazon-ec2-instance
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-linux-inst-ssh.html
---

# ec2-unrestricted-ssh: Unrestricted SSH Access in EC2

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nyeIJF8oCqf7oSKnTesU4luhsG9PN5mn67f38wPhdBbLT6K_0WoDpK2PkEHfjZrjqDMoAgsen0QQcFO7iThhm0o85w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ec2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for inbound rules in Amazon EC2 security groups that allow unrestricted SSH access (0.0.0.0/0 or ::/0) on TCP port 22, indicating a security risk by exposing the SSH server to the internet.

## PoC

```yaml
id: ec2-unrestricted-ssh
info:
  name: Unrestricted SSH Access in EC2
  author: princechaddha
  severity: high
  description: |
    Checks for inbound rules in Amazon EC2 security groups that allow unrestricted SSH access (0.0.0.0/0 or ::/0) on TCP port 22, indicating a security risk by exposing the SSH server to the internet.
  impact: |
    Unrestricted SSH access increases the risk of unauthorized access and potential brute force attacks against the SSH server, compromising the security of the EC2 instances.
  remediation: |
    Restrict SSH access in EC2 security groups to trusted IP addresses or ranges, adhering to the Principle of Least Privilege (POLP) and mitigating the risk of unauthorized access.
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
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=22 Name=ip-permission.to-port,Values=22 Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 22"'
# digest: 4b0a00483046022100e8074eceea770759e675b6129efa00627dced989dcc885eb2be386f01e6e6f20022100ef26f24ef231e9d10f9f1e8309f5fa0e24068ba4560570a071c1e82b36c2bd28:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-ssh-unrestricted-ssh-access-in-ec2.yaml`](../../pocs/2025/2025_ec2-unrestricted-ssh-unrestricted-ssh-access-in-ec2.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-ssh.yaml
- https://repost.aws/articles/ARVnhluhwQRgqejD5zA6NvyA/detecting-ec2-instances-exposed-to-unrestricted-ssh-access
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-ssh-access.html
- https://docs.aws.amazon.com/config/latest/developerguide/restricted-ssh.html
- https://www.cloudconformity.com/conformity-rules/EC2/unrestricted-ssh-access.html
- https://hub.prowler.com/check/ec2_instance_port_ssh_exposed_to_internet
- https://www.sysdig.com/blog/aws-secure-ssh-ec2-threats
- https://superuser.com/questions/907310/restricting-ssh-access-to-amazon-ec2-instance
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-linux-inst-ssh.html
