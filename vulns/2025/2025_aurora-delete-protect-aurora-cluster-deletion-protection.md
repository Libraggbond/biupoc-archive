---
title: 'aurora-delete-protect: Aurora Cluster Deletion Protection'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Aurora Cluster
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/aurora-delete-protect.yaml
biupoc_url: https://poc.biu.life/ti/Zd1Cgd5Xw_IBCb8Juf8wZtI-uQgNG78smTWPdNBAYqkxy8T93Se3VNZJm_BfY_vOJNrhZ7X3Jqx1R1FdGhThYA7KiNpQpA
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_DeleteCluster.html
- https://repost.aws/questions/QU2o4hJ6ZFQ0qFzlHgAS5DXg/how-to-disable-deletion-protection
- https://www.binadox.com/blog/binadox-article-aurora-serverless-deletion-protection/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/aurora-serverless-deletion-protection.html
- https://stackoverflow.com/questions/73796493/deletion-protection-in-an-aurora-cluster
- https://docs.cloudzero.com/docs/amazon-aurora-delete-clusters
- https://aws.amazon.com/about-aws/whats-new/2018/09/amazon-rds-now-provides-database-deletion-protection/
- https://repost.aws/knowledge-center/rds-error-delete-aurora-cluster
- https://mygit.osfipin.com/release/152181209
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/aurora-delete-protect.yaml
---

# aurora-delete-protect: Aurora Cluster Deletion Protection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Zd1Cgd5Xw_IBCb8Juf8wZtI-uQgNG78smTWPdNBAYqkxy8T93Se3VNZJm_BfY_vOJNrhZ7X3Jqx1R1FdGhThYA7KiNpQpA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Aurora Cluster
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon Aurora clusters have Deletion Protection enabled to prevent accidental data loss.

## PoC

```yaml
id: aurora-delete-protect
info:
  name: Aurora Cluster Deletion Protection
  author: princechaddha
  severity: medium
  description: |
    Ensure Amazon Aurora clusters have Deletion Protection enabled to prevent accidental data loss.
  impact: |
    Without Deletion Protection, Aurora clusters can be accidentally deleted, leading to irreversible data loss.
  remediation: |
    Enable Deletion Protection by modifying the Aurora cluster settings in the AWS Management Console or via the AWS CLI.
  reference:
    - https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/DBInstanceDeletionProtection.html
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
         aws rds describe-db-clusters --region $region --db-cluster-identifier $cluster--query 'DBClusters[*].DeletionProtection'

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - '"Deletion Protection safety feature is not enabled for " + cluster'
# digest: 4a0a00473045022100e3859aaaa478bed03d4d145c87c574732729a84d8b3ed7d08567e299719fc2120220507c3e70335448d850e74572c307f74cf8df2519ee6dbef76dee59035be39669:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aurora-delete-protect-aurora-cluster-deletion-protection.yaml`](../../pocs/2025/2025_aurora-delete-protect-aurora-cluster-deletion-protection.yaml)


## 参考链接

- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_DeleteCluster.html
- https://repost.aws/questions/QU2o4hJ6ZFQ0qFzlHgAS5DXg/how-to-disable-deletion-protection
- https://www.binadox.com/blog/binadox-article-aurora-serverless-deletion-protection/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/aurora-serverless-deletion-protection.html
- https://stackoverflow.com/questions/73796493/deletion-protection-in-an-aurora-cluster
- https://docs.cloudzero.com/docs/amazon-aurora-delete-clusters
- https://aws.amazon.com/about-aws/whats-new/2018/09/amazon-rds-now-provides-database-deletion-protection/
- https://repost.aws/knowledge-center/rds-error-delete-aurora-cluster
- https://mygit.osfipin.com/release/152181209
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/aurora-delete-protect.yaml
