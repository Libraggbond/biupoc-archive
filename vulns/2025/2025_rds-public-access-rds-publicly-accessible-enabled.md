---
title: 'rds-public-access: RDS Publicly Accessible - Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: rds-public-access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-public-access.yaml
biupoc_url: https://poc.biu.life/ti/fJC0yh8qUbCThyaS8zMa5Jyf9UwCiYba02jOBZnxC8qJeJPXbITjd851qHYVTOm3iTYphMJRdHE0DZo9q4ukAc-n1m8
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/security-public-private.html
- https://docs.aws.amazon.com/config/latest/developerguide/rds-instance-public-access-check.html
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/rds-instance-publicly-accessible/
- https://stackoverflow.com/questions/31867896/aws-rds-public-access
- https://www.binadox.com/blog/binadox-article-rds-publicly-accessible/
- https://cloud-kb.sentinelone.com/migration/rds-publicly-accessible
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/public-policies/public-2
- https://www.blinkops.com/blog/tracking-down-amazon-rds-instances-that-are-publicly-accessible
- https://aws.amazon.com/rds/features/security/
- https://help.drata.com/en/articles/9828787-test-220-aws-rds-public-access-restricted
---

# rds-public-access: RDS Publicly Accessible - Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fJC0yh8qUbCThyaS8zMa5Jyf9UwCiYba02jOBZnxC8qJeJPXbITjd851qHYVTOm3iTYphMJRdHE0DZo9q4ukAc-n1m8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：rds-public-access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Check for any public-facing Amazon RDS database instances provisioned within your AWS cloud account and restrict unauthorized access in order to minimize security risks.

## PoC

```yaml
id: rds-public-access

info:
  name: RDS Publicly Accessible - Enabled
  author: DhiyaneshDK
  severity: high
  description: |
    Check for any public-facing Amazon RDS database instances provisioned within your AWS cloud account and restrict unauthorized access in order to minimize security risks.
  impact: |
    The RDS instance is exposed to the internet, increasing the risk of unauthorized access, attacks, and data breaches.
  remediation: |
    To restrict access to a publicly accessible database instance, you must disable the PubliclyAccessible configuration flag, and update the security group associated with the database instance.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/RDS/rds-publicly-accessible.html
    - http://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html
  tags: cloud,devops,aws,amazon,rds,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let DBClusterIdentifier of iterate(template.dbclusters)){
    set("dbcluster", DBClusterIdentifier)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws rds describe-db-instances --region $region --output json --query 'DBInstances[*].DBInstanceIdentifier'

    extractors:
      - type: json
        name: dbclusters
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash

    source: |
        aws rds describe-db-instances --region $region --db-instance-identifier $dbcluster --query 'DBInstances[*].PubliclyAccessible' --output json

    matchers:
      - type: word
        words:
          - 'true'

    extractors:
      - type: dsl
        dsl:
          - 'dbcluster + " RDS Publicly Accessible Enabled"'
# digest: 490a00463044022075ab142a54c303da768f43e2f1fffb2cff947044687276541d502d1c8775827802203d104116062d66b986d781424ed0151bbcf2acb0dd457bfe8446bfa469245f25:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-public-access-rds-publicly-accessible-enabled.yaml`](../../pocs/2025/2025_rds-public-access-rds-publicly-accessible-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-public-access.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/security-public-private.html
- https://docs.aws.amazon.com/config/latest/developerguide/rds-instance-public-access-check.html
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/rds-instance-publicly-accessible/
- https://stackoverflow.com/questions/31867896/aws-rds-public-access
- https://www.binadox.com/blog/binadox-article-rds-publicly-accessible/
- https://cloud-kb.sentinelone.com/migration/rds-publicly-accessible
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/public-policies/public-2
- https://www.blinkops.com/blog/tracking-down-amazon-rds-instances-that-are-publicly-accessible
- https://aws.amazon.com/rds/features/security/
- https://help.drata.com/en/articles/9828787-test-220-aws-rds-public-access-restricted
