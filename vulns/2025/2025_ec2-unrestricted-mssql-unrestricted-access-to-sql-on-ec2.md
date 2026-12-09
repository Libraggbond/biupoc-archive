---
title: 'ec2-unrestricted-mssql: Unrestricted Access to SQL on EC2'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: ec2 unrestricted mssql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-mssql.yaml
biupoc_url: https://poc.biu.life/ti/bB7zUIly24dOMlHqMmQ6p7lmyyU9-Os7xHtzVClkcnT9ln5YDVi6IhRo0B-YgbYHw3ABhn5SXgKYBOwdJgYgS6otw44MFqxT
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-mssql-access.html
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-mssql-port-1433/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-mssql.yaml
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-mssql-open
- https://aquasecurity.github.io/cloud-security-remediation-guides/en/aws/ec2/open-sql-server.html
- https://www.detectx.com.au/category/aws/
- https://stackoverflow.com/questions/59474475/limiting-external-access-to-aws-sql-server-instance
- https://serverfault.com/questions/165952/connecting-to-mssql-on-ec2-from-local
---

# ec2-unrestricted-mssql: Unrestricted Access to SQL on EC2

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bB7zUIly24dOMlHqMmQ6p7lmyyU9-Os7xHtzVClkcnT9ln5YDVi6IhRo0B-YgbYHw3ABhn5SXgKYBOwdJgYgS6otw44MFqxT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ec2 unrestricted mssql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identifies open inbound access to Microsoft SQL Server on Amazon EC2 instances. Checks for security groups allowing unrestricted access (0.0.0.0/0 or ::/0) on TCP port 1433, increasing risks to SQL databases.

## PoC

```yaml
id: ec2-unrestricted-mssql
info:
  name: Unrestricted Access to SQL on EC2
  author: princechaddha
  severity: high
  description: |
    Identifies open inbound access to Microsoft SQL Server on Amazon EC2 instances. Checks for security groups allowing unrestricted access (0.0.0.0/0 or ::/0) on TCP port 1433, increasing risks to SQL databases.
  impact: |
    Unrestricted access on port 1433 exposes Microsoft SQL Server instances to potential unauthorized access, data breaches, and other security vulnerabilities.
  remediation: |
    Restrict inbound traffic on TCP port 1433 to known, secure IP addresses. Regularly review and update security group rules to maintain minimal access requirements.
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
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=1433 Name=ip-permission.to-port,Values=1433 Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 1433"'
# digest: 4a0a0047304502207ded666fc36983291e9e29c80b8e8297ec07c665ddd8005bc147950394d3d4a40221008d507174957d0e8330d4754995635fca0436c15cedf6e81c91e00b40acd7050c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-mssql-unrestricted-access-to-sql-on-ec2.yaml`](../../pocs/2025/2025_ec2-unrestricted-mssql-unrestricted-access-to-sql-on-ec2.yaml)


## 参考链接

- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-mssql-access.html
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-mssql-port-1433/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-mssql.yaml
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-mssql-open
- https://aquasecurity.github.io/cloud-security-remediation-guides/en/aws/ec2/open-sql-server.html
- https://www.detectx.com.au/category/aws/
- https://stackoverflow.com/questions/59474475/limiting-external-access-to-aws-sql-server-instance
- https://serverfault.com/questions/165952/connecting-to-mssql-on-ec2-from-local
