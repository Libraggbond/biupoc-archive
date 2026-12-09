---
title: 'ec2-unrestricted-mongodb: Unrestricted MongoDB Access in EC2'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ec2 unrestricted mongodb
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-mongodb.yaml
biupoc_url: https://poc.biu.life/ti/HqM9s3Hh_Yeg-0vIO4HG2tFNK6t13KY8plixQNtyQH2QPf9kjcRaRHlPjH3TKR3ERmS0sr6MX_zk7cx0lfeyphhl8Ec_dDp0pg
references:
- https://www.binadox.com/blog/binadox-article-unrestricted-mongodb-access/
- https://support.icompaas.com/support/solutions/articles/62000127019-ensure-security-groups-do-not-allow-unrestricted-ingress-access-to-mongodb-ports-27017-and-27018
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-mongodb-open
- https://www.detectx.com.au/category/aws/
- https://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
- https://oneuptime.com/blog/post/2026-03-31-mongodb-deploy-on-aws-ec2/view
- https://mygit.osfipin.com/release/152181209
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
---

# ec2-unrestricted-mongodb: Unrestricted MongoDB Access in EC2

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HqM9s3Hh_Yeg-0vIO4HG2tFNK6t13KY8plixQNtyQH2QPf9kjcRaRHlPjH3TKR3ERmS0sr6MX_zk7cx0lfeyphhl8Ec_dDp0pg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ec2 unrestricted mongodb
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identifies open access to MongoDB in AWS EC2 security groups, where inbound rules allow unrestricted access (0.0.0.0/0 or ::/0) to TCP port 27017. This poses a significant risk as it can lead to unauthorized access and potential data breaches.

## PoC

```yaml
id: ec2-unrestricted-mongodb
info:
  name: Unrestricted MongoDB Access in EC2
  author: princechaddha
  severity: critical
  description: |
    Identifies open access to MongoDB in AWS EC2 security groups, where inbound rules allow unrestricted access (0.0.0.0/0 or ::/0) to TCP port 27017. This poses a significant risk as it can lead to unauthorized access and potential data breaches.
  impact: |
    Allowing unrestricted access to MongoDB in EC2 can lead to unauthorized data access, data manipulation, or denial of service attacks, potentially resulting in critical data breaches and compliance violations.
  remediation: |
    Restrict MongoDB's TCP port 27017 access in EC2 security groups to only those IP addresses that require it, adhering to the principle of least privilege.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html
    - https://www.mongodb.com/docs/manual/security/
  tags: cloud,devops,aws,amazon,ec2,mongodb,aws-cloud-config

variables:
  region: "us-east-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=27017 Name=ip-permission.to-port,Values=27017 Name=ip-permission.cidr,Values='0.0.0.0/0' --query 'SecurityGroups[*].GroupId' --output json
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=27017 Name=ip-permission.to-port,Values=27017 Name=ip-permission.ipv6-cidr,Values='::/0' --query 'SecurityGroups[*].GroupId' --output json

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted mongodb access (0.0.0.0/0 or ::/0) on port 27017"'
# digest: 4a0a0047304502203a465249f028257d171c49320ac105363f845610d742358a5202ed495dfcf5d7022100af5268b013aca1dac33f4317fac268c5414f3003238986333b575c5a46deb398:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-mongodb-unrestricted-mongodb-access-in-ec2.yaml`](../../pocs/2025/2025_ec2-unrestricted-mongodb-unrestricted-mongodb-access-in-ec2.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-mongodb.yaml
- https://www.binadox.com/blog/binadox-article-unrestricted-mongodb-access/
- https://support.icompaas.com/support/solutions/articles/62000127019-ensure-security-groups-do-not-allow-unrestricted-ingress-access-to-mongodb-ports-27017-and-27018
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-mongodb-open
- https://www.detectx.com.au/category/aws/
- https://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
- https://oneuptime.com/blog/post/2026-03-31-mongodb-deploy-on-aws-ec2/view
- https://mygit.osfipin.com/release/152181209
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
