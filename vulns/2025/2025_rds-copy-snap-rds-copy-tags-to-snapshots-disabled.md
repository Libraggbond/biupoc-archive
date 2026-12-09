---
title: 'rds-copy-snap: RDS Copy Tags to Snapshots - Disabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: RDS Copy Tags to Snapshots
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-copy-snap.yaml
biupoc_url: https://poc.biu.life/ti/klJW-q6fWqUWbPGbXl9YXDZHl52raD1NYiJUNpyLVHFhznsznD85onYzlzf50mqIiSdckBkAV9h8w_89aOkpuWsfCLNU1PiHIA
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-2-60
- https://www.reddit.com/r/aws/comments/462ruc/rds_enabling_copy_tags_to_snapshots_on_existing/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-313
- https://orca.security/resources/blog/rds-database-instance-has-copy-tags-to-snapshots-disabled/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/scrt/sitecore-nuclei-exploit/blob/main/.new-additions
- https://hub.prowler.com/check/rds_instance_copy_tags_to_snapshots
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html
- https://support.icompaas.com/support/solutions/articles/62000233711-ensure-rds-db-instances-have-copy-tags-to-snapshots-enabled
- https://km.oslo.systems/updates/update-guides/946-copy-rds-tags-to-snapshot/
---

# rds-copy-snap: RDS Copy Tags to Snapshots - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/klJW-q6fWqUWbPGbXl9YXDZHl52raD1NYiJUNpyLVHFhznsznD85onYzlzf50mqIiSdckBkAV9h8w_89aOkpuWsfCLNU1PiHIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：RDS Copy Tags to Snapshots
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon RDS database instances make use of the Copy Tags to Snapshots feature in order to allow tags set on your database instances to be automatically copied to any automated or manual database snapshots that are created from these RDS instances.

## PoC

```yaml
id: rds-copy-snap

info:
  name: RDS Copy Tags to Snapshots - Disabled
  author: DhiyaneshDK
  severity: low
  description: |
    Ensure that your Amazon RDS database instances make use of the Copy Tags to Snapshots feature in order to allow tags set on your database instances to be automatically copied to any automated or manual database snapshots that are created from these RDS instances.
  impact: |
    Tags are not copied to snapshots, making it harder to track, manage, and identify snapshots for cost allocation, compliance, or organization.
  remediation: |
    Enable the "Copy Tags to Snapshots" option for the RDS instance in the AWS Management Console, CLI, or API to ensure that tags are automatically applied to any created snapshots.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/RDS/copy-tags-to-snapshot.html
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html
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
      aws rds describe-db-instances --region $region --output json --query 'DBInstances[?Engine==`mysql` || Engine==`postgres`].DBInstanceIdentifier | []'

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
        aws rds describe-db-instances --region $region --db-instance-identifier $dbcluster --query 'DBInstances[*].CopyTagsToSnapshot'

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - '"Copy Tags To Snapshot is not enable for instance " + dbcluster'
# digest: 4b0a004830460221009d904b350989755e3a37dde877817c5020331fbec3570485e37f76a31e42032b022100b422a3a28f78eb7ba2fc15d9e03d9b7d1bd9b49948bee87b4c9af85ad31bad02:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-copy-snap-rds-copy-tags-to-snapshots-disabled.yaml`](../../pocs/2025/2025_rds-copy-snap-rds-copy-tags-to-snapshots-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-copy-snap.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-2-60
- https://www.reddit.com/r/aws/comments/462ruc/rds_enabling_copy_tags_to_snapshots_on_existing/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-313
- https://orca.security/resources/blog/rds-database-instance-has-copy-tags-to-snapshots-disabled/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/scrt/sitecore-nuclei-exploit/blob/main/.new-additions
- https://hub.prowler.com/check/rds_instance_copy_tags_to_snapshots
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html
- https://support.icompaas.com/support/solutions/articles/62000233711-ensure-rds-db-instances-have-copy-tags-to-snapshots-enabled
- https://km.oslo.systems/updates/update-guides/946-copy-rds-tags-to-snapshot/
