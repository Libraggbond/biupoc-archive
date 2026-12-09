---
title: 'ec2-unrestricted-https: Unrestricted HTTPs on EC2'
cve: ''
severity: 高危
type: ''
vendor: ''
product: EC2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-https.yaml
biupoc_url: https://poc.biu.life/ti/f1yhw4kx5SnGi4ufJWfyChBpelPmPZ_fC4qwO-2T84D9AmsjU6HJlBRkeT3gTHAQth4GWBARAPqjf_qCEpX-AA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-https.yaml
- https://www.detectx.com.au/category/aws/
- https://mygit.osfipin.com/release/152181209
- https://projectdiscovery.io/blog/aws-cloud-security-config-review-using-nuclei-templates
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-ssh-access.html
---

# ec2-unrestricted-https: Unrestricted HTTPs on EC2

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f1yhw4kx5SnGi4ufJWfyChBpelPmPZ_fC4qwO-2T84D9AmsjU6HJlBRkeT3gTHAQth4GWBARAPqjf_qCEpX-AA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EC2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for inbound rules in EC2 security groups allowing unrestricted access (0.0.0.0/0) to TCP port 443, increasing exposure to potential breaches.

## PoC

```yaml
id: ec2-unrestricted-https
info:
  name: Unrestricted HTTPs on EC2
  author: princechaddha
  severity: critical
  description: |
    Checks for inbound rules in EC2 security groups allowing unrestricted access (0.0.0.0/0) to TCP port 443, increasing exposure to potential breaches.
  impact: |
    Unrestricted access to TCP port 443 can lead to unauthorized data exposure and increases the risk of security breaches.
  remediation: |
    Restrict inbound traffic on TCP port 443 to only necessary IP addresses, adhering to the principle of least privilege.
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
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=443 Name=ip-permission.to-port,Values=443 Name=ip-permission.cidr,Values='0.0.0.0/0' --query 'SecurityGroups[*].GroupId' --output json

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 443"'
# digest: 4b0a00483046022100ed1d020849f7e7bf9c39cfc00d17bb3bd2c27309f8d2fc2deb1705f3affa25470221009e2c2adcd2de63f1c326c2716ffe1ab90eedf9f55978f71cc45f7d0e0db4c2e1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-https-unrestricted-https-on-ec2.yaml`](../../pocs/2025/2025_ec2-unrestricted-https-unrestricted-https-on-ec2.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-https.yaml
- https://www.detectx.com.au/category/aws/
- https://mygit.osfipin.com/release/152181209
- https://projectdiscovery.io/blog/aws-cloud-security-config-review-using-nuclei-templates
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-ssh-access.html
