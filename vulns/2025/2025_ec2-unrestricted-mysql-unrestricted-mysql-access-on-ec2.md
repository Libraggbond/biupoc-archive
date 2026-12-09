---
title: 'ec2-unrestricted-mysql: Unrestricted MySQL Access on EC2'
cve: ''
severity: 高危
type: ''
vendor: oracle
product: ec2-unrestricted-mysql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-mysql.yaml
biupoc_url: https://poc.biu.life/ti/1BBfr0VO5fNOifpRVv0pcb0h_ExRITstTWKIqGDVNIK5OMSTlWsLkBoHIwtDxAe6YbhiMIZ2hRevFWhXy5KixdjqvVhsQjI
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-mysql-access.html
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-mysql-port-3306/
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-mysql-open
- https://serverfault.com/questions/978200/access-aws-ec2-mysql-instance-remotely-best-practice
- https://stackoverflow.com/questions/9766014/connect-to-mysql-on-amazon-ec2-from-a-remote-server
- https://mygit.osfipin.com/release/152181209
- https://www.detectx.com.au/category/aws/
---

# ec2-unrestricted-mysql: Unrestricted MySQL Access on EC2

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1BBfr0VO5fNOifpRVv0pcb0h_ExRITstTWKIqGDVNIK5OMSTlWsLkBoHIwtDxAe6YbhiMIZ2hRevFWhXy5KixdjqvVhsQjI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ec2-unrestricted-mysql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identifies unrestricted inbound access to MySQL database servers on Amazon EC2 instances, specifically targeting TCP port 3306.

## PoC

```yaml
id: ec2-unrestricted-mysql
info:
  name: Unrestricted MySQL Access on EC2
  author: princechaddha
  severity: critical
  description: |
    Identifies unrestricted inbound access to MySQL database servers on Amazon EC2 instances, specifically targeting TCP port 3306.
  impact: |
    Unrestricted access to MySQL can lead to unauthorized data access, data manipulation, or exploitation of the database server.
  remediation: |
    Restrict inbound access on TCP port 3306 to known, necessary IP addresses or ranges, and avoid using 0.0.0.0/0 or ::/0.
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
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=3306 Name=ip-permission.to-port,Values=3306 Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted mongodb access (0.0.0.0/0 or ::/0) on port 3306"'
# digest: 4a0a004730450220379ae098344f900d09a5e567fbaa8710574c075fc8e59deb1a90044cd23247c5022100d0a0a87c1651e02b7998c3f1b036bd1060f20be24303b647b5cb7536a32180a9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-mysql-unrestricted-mysql-access-on-ec2.yaml`](../../pocs/2025/2025_ec2-unrestricted-mysql-unrestricted-mysql-access-on-ec2.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-mysql.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-mysql-access.html
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-mysql-port-3306/
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-mysql-open
- https://serverfault.com/questions/978200/access-aws-ec2-mysql-instance-remotely-best-practice
- https://stackoverflow.com/questions/9766014/connect-to-mysql-on-amazon-ec2-from-a-remote-server
- https://mygit.osfipin.com/release/152181209
- https://www.detectx.com.au/category/aws/
