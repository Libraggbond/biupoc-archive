---
title: 'ec2-unrestricted-oracle: Unrestricted Oracle DB Access'
cve: ''
severity: 高危
type: ''
vendor: oracle
product: oracle
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-oracle.yaml
biupoc_url: https://poc.biu.life/ti/2wXH5w1QgQApPiSSZXUE_eXWw1Or0Xck6Oc_ii7j7n4V9o8OCzKFia40ENsgFUhXV7uPe8zT_ekON-dmV6-TDXon
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-oracle-access.html
- https://support.icompaas.com/support/solutions/articles/62000127015-ensure-security-groups-do-not-allow-unrestricted-ingress-access-to-oracle-ports-1521-or-2483
- https://docs.datadoghq.com/security/default_rules/217-7aa-796/
- https://cloudanix.com/docs/aws/audit/ec2monitoring/rules/unrestricted_oracle_access_remediation
- https://mygit.osfipin.com/release/152181209
- https://www.detectx.com.au/category/aws/
---

# ec2-unrestricted-oracle: Unrestricted Oracle DB Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2wXH5w1QgQApPiSSZXUE_eXWw1Or0Xck6Oc_ii7j7n4V9o8OCzKFia40ENsgFUhXV7uPe8zT_ekON-dmV6-TDXon) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：oracle
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identifies unrestricted inbound access to Oracle databases in Amazon EC2 instances, which increases the risk of unauthorized access and attacks.

## PoC

```yaml
id: ec2-unrestricted-oracle
info:
  name: Unrestricted Oracle DB Access
  author: princechaddha
  severity: critical
  description: |
    Identifies unrestricted inbound access to Oracle databases in Amazon EC2 instances, which increases the risk of unauthorized access and attacks.
  impact: |
    Allows potential unauthorized access to the Oracle database, leading to data leakage, data manipulation, or further exploitation.
  remediation: |
    Restrict inbound traffic on TCP port 1521 to known IPs or ranges and employ strict access controls.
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
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=1521 Name=ip-permission.to-port,Values=1521 Name=ip-permission.cidr,Values='0.0.0.0/0' --query 'SecurityGroups[*].GroupId' --output json

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 1521"'
# digest: 4b0a00483046022100ece90528d2a01b89f8b9e456f29d546cc38f803ac1cdbf2dfecf2115fe30ea9f0221008c11f50da4ca6e2852bbae8f47db243348aec84e1566e3df378e633c5e2f40d9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-oracle-unrestricted-oracle-db-access.yaml`](../../pocs/2025/2025_ec2-unrestricted-oracle-unrestricted-oracle-db-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-oracle.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-oracle-access.html
- https://support.icompaas.com/support/solutions/articles/62000127015-ensure-security-groups-do-not-allow-unrestricted-ingress-access-to-oracle-ports-1521-or-2483
- https://docs.datadoghq.com/security/default_rules/217-7aa-796/
- https://cloudanix.com/docs/aws/audit/ec2monitoring/rules/unrestricted_oracle_access_remediation
- https://mygit.osfipin.com/release/152181209
- https://www.detectx.com.au/category/aws/
