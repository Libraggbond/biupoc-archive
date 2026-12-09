---
title: 'rds-encryption-check: RDS Instance Encryption'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RDS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-encryption-check.yaml
biupoc_url: https://poc.biu.life/ti/pbNA1QPh3Eatbg6u3f_kOxxUXWTQmV7VNw-ELYFcOJfXtOvVIY4wW9_vxCFUnY9572pcCvkIgOdFB-WLTCc
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Encryption.html
- https://www.nops.io/unencrypted-aws-rds-instances/
- https://www.plerion.com/cloud-knowledge-base/ensure-that-encryption-at-rest-is-enabled-for-rds-instances
- https://dev.to/aws-builders/how-to-encrypt-an-unencrypted-rds-db-instance-262g
- https://stackoverflow.com/questions/53462672/how-to-validate-that-data-inside-an-rds-database-is-encrypted-at-rest
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:b9e64122c288351cd860e51aa593672a
- https://repost.aws/knowledge-center/rds-encrypt-instance-mysql-mariadb
- https://www.stream.security/rules/ensure-rds-database-instances-have-storage-encryption-enabled
- https://github.com/alitalhahere/CloudGuard/blob/main/README.md
---

# rds-encryption-check: RDS Instance Encryption

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pbNA1QPh3Eatbg6u3f_kOxxUXWTQmV7VNw-ELYFcOJfXtOvVIY4wW9_vxCFUnY9572pcCvkIgOdFB-WLTCc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RDS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon RDS database instances are encrypted to fulfill compliance requirements for data-at-rest encryption.

## PoC

```yaml
id: rds-encryption-check
info:
  name: RDS Instance Encryption
  author: princechaddha
  severity: high
  description: |
    Ensure that your Amazon RDS database instances are encrypted to fulfill compliance requirements for data-at-rest encryption.
  impact: |
    Non-encrypted RDS instances may lead to data breaches, failing to comply with data protection regulations, which could result in hefty fines and loss of reputation.
  remediation: |
    Enable encryption for your Amazon RDS instances by modifying the instance and setting the "Storage Encrypted" option to true. For new instances, enable encryption within the launch wizard.
  reference:
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,rds,aws-cloud-config
variables:
  region: "ap-northeast-1"

flow: |
  code(1)
  for(let DBInstances of iterate(template.instances)){
    set("db", DBInstances)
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
        name: instances
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws rds describe-db-instances --region $region --db-instance-identifier $db --query 'DBInstances[*].{"StorageEncrypted":StorageEncrypted,"KmsKeyId":KmsKeyId}'

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - '"The encryption of data at rest is not enabled for " + db + " RDS database instance"'
# digest: 4b0a00483046022100fbf2edd268c9635bbd530350e8ebc73f889d847a62d987267024eec5d0271e8e0221009966d74dfc170d097cb4a123d92ff610254c776016ec8f940c08c007c56d7080:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-encryption-check-rds-instance-encryption.yaml`](../../pocs/2025/2025_rds-encryption-check-rds-instance-encryption.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-encryption-check.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Encryption.html
- https://www.nops.io/unencrypted-aws-rds-instances/
- https://www.plerion.com/cloud-knowledge-base/ensure-that-encryption-at-rest-is-enabled-for-rds-instances
- https://dev.to/aws-builders/how-to-encrypt-an-unencrypted-rds-db-instance-262g
- https://stackoverflow.com/questions/53462672/how-to-validate-that-data-inside-an-rds-database-is-encrypted-at-rest
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:b9e64122c288351cd860e51aa593672a
- https://repost.aws/knowledge-center/rds-encrypt-instance-mysql-mariadb
- https://www.stream.security/rules/ensure-rds-database-instances-have-storage-encryption-enabled
- https://github.com/alitalhahere/CloudGuard/blob/main/README.md
