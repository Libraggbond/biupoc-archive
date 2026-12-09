---
title: 'ec2-unrestricted-pgsql: Unrestricted PostgreSQL Access'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-pgsql.yaml
biupoc_url: https://poc.biu.life/ti/0QcGyWrgKVPd6TyuZe2yRzfgdrPiRbOuYFBstWVyI4J1dwcHJuEAQ3l6kA4n69jv7JoGIVLJGNlkZ0JMSY-0aakLJG5y
references:
- https://cloudanix.com/docs/aws/audit/ec2monitoring/rules/unrestricted_postgresql_access
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-postgresql-open
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-postgresql-access.html
- https://support.icompaas.com/support/solutions/articles/62000127017-ensure-security-groups-do-not-allow-unrestricted-ingress-access-to-postgres-port-5432
- https://www.binadox.com/blog/binadox-article-unrestricted-postgresql-access/
- https://hub.prowler.com/check/ec2_instance_port_postgresql_exposed_to_internet
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/security-group-ingress-any.html
---

# ec2-unrestricted-pgsql: Unrestricted PostgreSQL Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0QcGyWrgKVPd6TyuZe2yRzfgdrPiRbOuYFBstWVyI4J1dwcHJuEAQ3l6kA4n69jv7JoGIVLJGNlkZ0JMSY-0aakLJG5y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identifies unrestricted inbound access to PostgreSQL databases in Amazon EC2 security groups, which can expose databases to security risks.

## PoC

```yaml
id: ec2-unrestricted-pgsql
info:
  name: Unrestricted PostgreSQL Access
  author: princechaddha
  severity: critical
  description: |
    Identifies unrestricted inbound access to PostgreSQL databases in Amazon EC2 security groups, which can expose databases to security risks.
  impact: |
    Unrestricted access on TCP port 5432 increases vulnerability to unauthorized access and potential data breaches.
  remediation: |
    Restrict inbound traffic to PostgreSQL servers by setting stringent rules in EC2 security groups, limiting access to specific IPs or ranges.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-network-security.html#security-group-rules
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config

variables:
  region: "us-east-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=5432 Name=ip-permission.to-port,Values=5432 Name=ip-permission.cidr,Values='0.0.0.0/0' --query 'SecurityGroups[*].GroupId' --output json

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 5432"'
# digest: 4a0a0047304502207fbe0465e1e3fd458e80aff1c5afb78024abf6239136274b44977d468a0a33b5022100c40061c163a4bd3bb4b263eb6de785feaef9723ccd780bcb2d1d4f733efc4506:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-pgsql-unrestricted-postgresql-access.yaml`](../../pocs/2025/2025_ec2-unrestricted-pgsql-unrestricted-postgresql-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-pgsql.yaml
- https://cloudanix.com/docs/aws/audit/ec2monitoring/rules/unrestricted_postgresql_access
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-postgresql-open
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-postgresql-access.html
- https://support.icompaas.com/support/solutions/articles/62000127017-ensure-security-groups-do-not-allow-unrestricted-ingress-access-to-postgres-port-5432
- https://www.binadox.com/blog/binadox-article-unrestricted-postgresql-access/
- https://hub.prowler.com/check/ec2_instance_port_postgresql_exposed_to_internet
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/security-group-ingress-any.html
