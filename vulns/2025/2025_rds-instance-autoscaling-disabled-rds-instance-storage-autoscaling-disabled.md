---
title: 'rds-instance-autoscaling-disabled: RDS Instance Storage AutoScaling - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: rds
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-instance-autoscaling-disabled.yaml
biupoc_url: https://poc.biu.life/ti/f_3ol8cGhqKfY1o3Iw0RGcuVFopaTq_WCtnr5O9JA1mBrASRdQTcb09e3ETxG0eKMxc_3YferoJa3UPclPtjJjva0VwFME3RzYQ9vmdZ8cVKHiIozXF1
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.Autoscaling.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/enable-rds-storage-autoscaling.html
- https://oneuptime.com/blog/post/2026-02-12-enable-rds-storage-auto-scaling/view
- https://repost.aws/questions/QUuIqp-Z6STLmEVkhaTVkZKA/rds-postgres-autoscaling-and-storage-issue
- https://www.stream.security/rules/ensure-rds-instances-have-storage-autoscaling-feature-enabled
- https://github.com/awslabs/aws-saas-boost/discussions/102
- https://stackoverflow.com/questions/69718674/enable-aws-rds-auto-scaling-via-cloudformation
- https://support.huaweicloud.com/intl/en-us/usermanual-rds-mysql/rds_05_0039.html
- https://www.reddit.com/r/aws/comments/v836ak/rds_enable_autoscaling_storage_downtime/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
---

# rds-instance-autoscaling-disabled: RDS Instance Storage AutoScaling - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f_3ol8cGhqKfY1o3Iw0RGcuVFopaTq_WCtnr5O9JA1mBrASRdQTcb09e3ETxG0eKMxc_3YferoJa3UPclPtjJjva0VwFME3RzYQ9vmdZ8cVKHiIozXF1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：rds
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Storage AutoScaling feature is enabled for your Amazon RDS database instances in order to provide dynamic scaling support for the database's storage based on your RDS application needs.

## PoC

```yaml
id: rds-instance-autoscaling-disabled

info:
  name: RDS Instance Storage AutoScaling - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that the Storage AutoScaling feature is enabled for your Amazon RDS database instances in order to provide dynamic scaling support for the database's storage based on your RDS application needs.
  impact: |
    The RDS instance may run out of storage, leading to potential application downtime or performance degradation due to lack of disk space.
  remediation: |
    Enable storage autoscaling for the RDS instance in the AWS Management Console or via CLI/API to automatically adjust storage capacity as needed.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/RDS/enable-rds-storage-autoscaling.html
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.StorageTypes.html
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
        aws rds describe-db-instances --region $region --db-instance-identifier $dbcluster --query 'DBInstances[*].MaxAllocatedStorage' --output json

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'dbcluster + " RDS Instance Storage AutoScaling is Disabled"'
# digest: 4b0a00483046022100c4214904851e1abc1c6deb9dd661cba059c3c73724311458790c515856cf681e022100ac7dde70bb47e7c9a08eacbdc59f4ef4381555fa5b5efec4260a2124b15fb5a8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-instance-autoscaling-disabled-rds-instance-storage-autoscaling-disabled.yaml`](../../pocs/2025/2025_rds-instance-autoscaling-disabled-rds-instance-storage-autoscaling-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-instance-autoscaling-disabled.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.Autoscaling.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/enable-rds-storage-autoscaling.html
- https://oneuptime.com/blog/post/2026-02-12-enable-rds-storage-auto-scaling/view
- https://repost.aws/questions/QUuIqp-Z6STLmEVkhaTVkZKA/rds-postgres-autoscaling-and-storage-issue
- https://www.stream.security/rules/ensure-rds-instances-have-storage-autoscaling-feature-enabled
- https://github.com/awslabs/aws-saas-boost/discussions/102
- https://stackoverflow.com/questions/69718674/enable-aws-rds-auto-scaling-via-cloudformation
- https://support.huaweicloud.com/intl/en-us/usermanual-rds-mysql/rds_05_0039.html
- https://www.reddit.com/r/aws/comments/v836ak/rds_enable_autoscaling_storage_downtime/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
