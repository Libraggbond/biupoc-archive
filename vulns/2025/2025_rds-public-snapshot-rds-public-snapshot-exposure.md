---
title: 'rds-public-snapshot: RDS Public Snapshot Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: rds-public-snapshot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-public-snapshot.yaml
biupoc_url: https://poc.biu.life/ti/Ji7zOle7GRHIUfvdj2B-mKDiFZDl5Ydtc_CfSdFMs6d6QT8WZfe3O62oALrGVnfmHfweFwZIl-1COjTZ2tv89A
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ShareSnapshot.Public.html
- https://www.mitiga.io/blog/how-mitiga-found-pii-in-exposed-amazon-rds-snapshots
- https://www.binadox.com/blog/binadox-article-public-snapshots/
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/rds-snapshot-publicly-shared/
- https://avd.aquasec.com/misconfig/aws/rds/rds-snapshot-publicly-accessible/
- https://www.darkreading.com/cloud-security/thousands-amazon-rds-snapshots-leaking-corporate-pii
- https://projectdiscovery.io/blog/aws-cloud-security-config-review-using-nuclei-templates
- https://thehackernews.com/2022/11/researchers-discover-hundreds-of-amazon.html
- https://www.reddit.com/r/aws/comments/k1lfo7/rds_public_snapshots_what_and_why/
- https://repost.aws/questions/QU8vEVmzXYRUeqgHy917-AAw/rds-public-snapshots
---

# rds-public-snapshot: RDS Public Snapshot Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ji7zOle7GRHIUfvdj2B-mKDiFZDl5Ydtc_CfSdFMs6d6QT8WZfe3O62oALrGVnfmHfweFwZIl-1COjTZ2tv89A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：rds-public-snapshot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if AWS RDS database snapshots are publicly accessible, risking exposure of sensitive data.

## PoC

```yaml
id: rds-public-snapshot
info:
  name: RDS Public Snapshot Exposure
  author: princechaddha
  severity: high
  description: |
    Checks if AWS RDS database snapshots are publicly accessible, risking exposure of sensitive data.
  impact: |
    Public snapshots can expose sensitive data to unauthorized users, leading to potential data breaches.
  remediation: |
    Modify the snapshot's visibility settings to ensure it is not public, only shared with specific AWS accounts.
  reference:
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ShareSnapshot.html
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
      aws rds describe-db-snapshots  --region $region  --snapshot-type manual  --output json  --query 'DBSnapshots[*].DBSnapshotIdentifier'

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
         aws rds describe-db-snapshot-attributes --region $region --db-snapshot-identifier $snapshot  --query 'DBSnapshotAttributesResult.DBSnapshotAttributes'

    matchers:
      - type: word
        words:
          - '"all"'

    extractors:
      - type: dsl
        dsl:
          - '"RDS snapshot " + snapshot + " is public"'
# digest: 4a0a0047304502210095c4d7f8b1d8ccd88d2d2dc7419439aec85ffdfb81f22f0d0ab8f323b8683858022032a09c09060b762b583feccfecfa559177fac2e307cf4eb04873f8601cfc443c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-public-snapshot-rds-public-snapshot-exposure.yaml`](../../pocs/2025/2025_rds-public-snapshot-rds-public-snapshot-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-public-snapshot.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ShareSnapshot.Public.html
- https://www.mitiga.io/blog/how-mitiga-found-pii-in-exposed-amazon-rds-snapshots
- https://www.binadox.com/blog/binadox-article-public-snapshots/
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/rds-snapshot-publicly-shared/
- https://avd.aquasec.com/misconfig/aws/rds/rds-snapshot-publicly-accessible/
- https://www.darkreading.com/cloud-security/thousands-amazon-rds-snapshots-leaking-corporate-pii
- https://projectdiscovery.io/blog/aws-cloud-security-config-review-using-nuclei-templates
- https://thehackernews.com/2022/11/researchers-discover-hundreds-of-amazon.html
- https://www.reddit.com/r/aws/comments/k1lfo7/rds_public_snapshots_what_and_why/
- https://repost.aws/questions/QU8vEVmzXYRUeqgHy917-AAw/rds-public-snapshots
