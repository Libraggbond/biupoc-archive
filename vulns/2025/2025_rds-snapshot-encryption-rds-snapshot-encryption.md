---
title: 'rds-snapshot-encryption: RDS Snapshot Encryption'
cve: ''
severity: 中危
type: ''
vendor: ''
product: RDS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-snapshot-encryption.yaml
biupoc_url: https://poc.biu.life/ti/TCzG7LGxIRUypynApVR-SXXve7t-GU7vJpH65zz8D9yRFsk2RQxEX3cfLTLLXvg3Qifc269vfoqL7ls
references:
- https://docs.aws.amazon.com/config/latest/developerguide/rds-snapshot-encrypted.html
- https://repost.aws/knowledge-center/encrypt-rds-snapshots
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/share-encrypted-snapshot.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html
- https://blog.skeddly.com/2018/02/encrypting-an-unencrypted-rds-snapshot.html
- https://www.binadox.com/blog/binadox-article-snapshot-encrypted/
- https://www.cloudthat.com/resources/blog/end-to-end-amazon-rds-snapshot-encryption-with-aws-kms-and-cmks/
- https://cloud-kb.sentinelone.com/migration/rds-snapshot-encryption-disabled
---

# rds-snapshot-encryption: RDS Snapshot Encryption

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TCzG7LGxIRUypynApVR-SXXve7t-GU7vJpH65zz8D9yRFsk2RQxEX3cfLTLLXvg3Qifc269vfoqL7ls) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：RDS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon RDS database snapshots are encrypted for data-at-rest compliance within AWS environments.

## PoC

```yaml
id: rds-snapshot-encryption
info:
  name: RDS Snapshot Encryption
  author: princechaddha
  severity: medium
  description: |
    Ensure Amazon RDS database snapshots are encrypted for data-at-rest compliance within AWS environments.
  impact: |
    Unencrypted RDS snapshots can expose sensitive data to unauthorized access, risking data breach and non-compliance penalties.
  remediation: |
    Enable encryption for RDS snapshots by using AWS KMS Customer Master Keys (CMKs) for enhanced data security and compliance.
  reference:
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_EncryptSnapshot.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,rds,aws-cloud-config
variables:
  region: "ap-northeast-1"

flow: |
  code(1)
  for(let RDPsnaps of iterate(template.snapshots)){
    set("snapshot", RDPsnaps)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws rds describe-db-snapshots --region $region --snapshot-type manual --output json --query 'DBSnapshots[*].DBSnapshotIdentifier'

    extractors:
      - type: json
        name: snapshots
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws rds describe-db-snapshots --region $region --db-snapshot-identifier $snapshot --query 'DBSnapshots[*].Encrypted'

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - '"Amazon RDS database snapshot " + snapshot + " is not encrypted"'
# digest: 4a0a0047304502201d95938e7527cf027ea27405441db817a139bd5f7ae6273c2d0285b8df4436a90221009af5fede920003116fbbb1f20eee1c7b1a14f5b7fd343a5b5f72ff6c9f7675eb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-snapshot-encryption-rds-snapshot-encryption.yaml`](../../pocs/2025/2025_rds-snapshot-encryption-rds-snapshot-encryption.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-snapshot-encryption.yaml
- https://docs.aws.amazon.com/config/latest/developerguide/rds-snapshot-encrypted.html
- https://repost.aws/knowledge-center/encrypt-rds-snapshots
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/share-encrypted-snapshot.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html
- https://blog.skeddly.com/2018/02/encrypting-an-unencrypted-rds-snapshot.html
- https://www.binadox.com/blog/binadox-article-snapshot-encrypted/
- https://www.cloudthat.com/resources/blog/end-to-end-amazon-rds-snapshot-encryption-with-aws-kms-and-cmks/
- https://cloud-kb.sentinelone.com/migration/rds-snapshot-encryption-disabled
