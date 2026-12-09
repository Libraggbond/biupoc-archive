---
title: 'public-actiontrail-bucket: ActionTrail Log Buckets - Publicly Exposed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ActionTrail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/actiontrail/public-actiontrail-bucket.yaml
biupoc_url: https://poc.biu.life/ti/YNFBsDrJvroULaNmzSCsx9h_PgI2Y0mbtB4GM5IebDe1cKlN34RIRRgY9o-2-SImxfIDNsmMod4P2bbkVkXCInkYOjFCJKGsMipDzinL0C5T
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cloud/alibaba/actiontrail/public-actiontrail-bucket.yaml
- https://tencentcloud.csdn.net/69ea890d54b52172bc6e7e5f.html
- https://hub.prowler.com/check/actiontrail_oss_bucket_not_publicly_accessible
- https://avd.aquasec.com/misconfig/alibaba/actiontrail/actiontrail-global-export-logs/
---

# public-actiontrail-bucket: ActionTrail Log Buckets - Publicly Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YNFBsDrJvroULaNmzSCsx9h_PgI2Y0mbtB4GM5IebDe1cKlN34RIRRgY9o-2-SImxfIDNsmMod4P2bbkVkXCInkYOjFCJKGsMipDzinL0C5T) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ActionTrail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identify any publicly accessible ActionTrail trail log buckets in order to determine if your Alibaba Cloud account could be at risk. A publicly accessible trail bucket is a bucket were all users, including anonymous users, can perform read and write operations on the objects within the bucket.

## PoC

```yaml
id: public-actiontrail-bucket

info:
  name: ActionTrail Log Buckets - Publicly Exposed
  author: ritikchaddha
  severity: high
  description: |
    Identify any publicly accessible ActionTrail trail log buckets in order to determine if your Alibaba Cloud account could be at risk. A publicly accessible trail bucket is a bucket were all users, including anonymous users, can perform read and write operations on the objects within the bucket.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ActionTrail/trail-bucket-publicly-accessible.html
  metadata:
    max-request: 2
    verified: true
  tags: cloud,devops,aliyun,alibaba,aliyun-cloud-config,actiontrail

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for (let BucketName of iterate(template.bucketname)) {
    set("bucket", BucketName)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun actiontrail DescribeTrails --region $region

    extractors:
      - type: json
        name: bucketname
        internal: true
        json:
          - '.TrailList[].OssBucketName'

  - engine:
      - sh
      - bash
    source: |
      ossutil stat oss://$bucket

    matchers:
      - type: regex
        regex:
          - 'ACL.*:.*public-read-write'

    extractors:
      - type: dsl
        dsl:
          - 'bucket + " Bucket associated with ActionTrail trail is publicly accessible"'
# digest: 4b0a004830460221009ad0983bbbc67aceaeefae2e0f2f98390937e979ed51482d79b61c41c11d662602210098b877f52c1cf1cc3273194270ad3d4dbdd9f07b50237fb110adcce97771bb0c:41987585204b393149694b2205534b1a
```

独立文件：[`pocs/2025/2025_public-actiontrail-bucket-actiontrail-log-buckets-publicly-exposed.yaml`](../../pocs/2025/2025_public-actiontrail-bucket-actiontrail-log-buckets-publicly-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/actiontrail/public-actiontrail-bucket.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cloud/alibaba/actiontrail/public-actiontrail-bucket.yaml
- https://tencentcloud.csdn.net/69ea890d54b52172bc6e7e5f.html
- https://hub.prowler.com/check/actiontrail_oss_bucket_not_publicly_accessible
- https://avd.aquasec.com/misconfig/alibaba/actiontrail/actiontrail-global-export-logs/
