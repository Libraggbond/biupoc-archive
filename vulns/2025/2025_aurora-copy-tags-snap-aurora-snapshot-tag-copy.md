---
title: 'aurora-copy-tags-snap: Aurora Snapshot Tag Copy'
cve: ''
severity: 高危
type: ''
vendor: ''
product: aurora-copy-tags-snap
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/aurora-copy-tags-snap.yaml
biupoc_url: https://poc.biu.life/ti/Koiby9_lNwwKyv5nxAkyy8AGQMah7azBQh-UTMHSbf-InTNfJxCszd8VFpOhKo9KFWBuwaAafDdVpumOW8o-INA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/aurora-copy-tags-snap.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Tagging.html
- https://aws.amazon.com/about-aws/whats-new/2019/03/copy-tags-from-an-amazon-aurora-postgresql-cluster-to-a-database-snapshot/
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
---

# aurora-copy-tags-snap: Aurora Snapshot Tag Copy

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Koiby9_lNwwKyv5nxAkyy8AGQMah7azBQh-UTMHSbf-InTNfJxCszd8VFpOhKo9KFWBuwaAafDdVpumOW8o-INA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：aurora-copy-tags-snap
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures Amazon Aurora clusters have Copy Tags to Snapshots feature enabled to automatically copy tags from clusters to snapshots.

## PoC

```yaml
id: aurora-copy-tags-snap
info:
  name: Aurora Snapshot Tag Copy
  author: princechaddha
  severity: high
  description: |
    Ensures Amazon Aurora clusters have Copy Tags to Snapshots feature enabled to automatically copy tags from clusters to snapshots.
  impact: |
    Without this, tags identifying ownership, purpose, or other critical information aren't propagated to snapshots, complicating management and compliance.
  remediation: |
    Enable Copy Tags to Snapshots for Aurora clusters via the AWS Management Console or modify the DB cluster to include this feature using AWS CLI.
  reference:
    - https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Tagging.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,aurora,rds,aws-cloud-config
variables:
  region: "ap-northeast-1"

flow: |
  code(1)
  for(let clustername of iterate(template.clusters)){
    set("cluster", clustername)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws rds describe-db-clusters --region $region --output json --query 'DBClusters[?Engine==`aurora-mysql` || Engine==`aurora-postgresql`].DBClusterIdentifier | []'

    extractors:
      - type: json
        name: clusters
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws rds describe-db-clusters --region $region --db-cluster-identifier $cluster --query 'DBClusters[*].CopyTagsToSnapshot'

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - '"Copy Tags To Snapshot is not enable for cluster " + cluster'
# digest: 4b0a00483046022100adcc2aca4be6c79b741ac1016426e4cbe87627e6ad1136e2400b8d55995b5db5022100a8eaf1d0398572eda3b00ef1ccf2a83d897c90884d2e1cffb90954e03903cc93:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aurora-copy-tags-snap-aurora-snapshot-tag-copy.yaml`](../../pocs/2025/2025_aurora-copy-tags-snap-aurora-snapshot-tag-copy.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/aurora-copy-tags-snap.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Tagging.html
- https://aws.amazon.com/about-aws/whats-new/2019/03/copy-tags-from-an-amazon-aurora-postgresql-cluster-to-a-database-snapshot/
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
