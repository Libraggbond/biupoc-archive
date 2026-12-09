---
title: 'access-logoss-disabled: Access Logging for OSS Buckets - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: access-logoss-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/access-logoss-disabled.yaml
biupoc_url: https://poc.biu.life/ti/LvZNDwpsE3fqdWHt7Dx_C03Iuv_lTolXodovNHt6enQ8PbQN0JO275Ea84SLsR0oeBOA_oeV_J1klTavyYB1B1-mvrgcUQsfG3BZ-QYabQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/enable-bucket-access-logging.html
- https://www.alibabacloud.com/help/en/cloud-config/latest/oss-bucket-logging-enabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-logging-policies/ensure-alibaba-cloud-oss-bucket-has-access-logging-enabled
- https://orca.security/resources/blog/alicloud-oss-bucket-without-access-logging/
---

# access-logoss-disabled: Access Logging for OSS Buckets - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LvZNDwpsE3fqdWHt7Dx_C03Iuv_lTolXodovNHt6enQ8PbQN0JO275Ea84SLsR0oeBOA_oeV_J1klTavyYB1B1-mvrgcUQsfG3BZ-QYabQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：access-logoss-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Disabling access logging for OSS buckets reduces the ability to monitor and audit access, increasing the risk of undetected unauthorized activity.

## PoC

```yaml
id: access-logoss-disabled

info:
  name: Access Logging for OSS Buckets - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Disabling access logging for OSS buckets reduces the ability to monitor and audit access, increasing the risk of undetected unauthorized activity.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/enable-bucket-access-logging.html
    - https://www.alibabacloud.com/help/en/oss/user-guide/getting-started
    - https://www.alibabacloud.com/help/en/oss/user-guide/enable-logging
  metadata:
    max-request: 2
    verified: true
  tags: cloud,devops,aliyun,alibaba,aliyun-cloud-config,alibaba-oss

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
      aliyun oss ls --region $region

    extractors:
      - type: regex
        name: bucketname
        internal: true
        regex:
          - 'oss://([a-zA-Z0-9-]+)'

  - engine:
      - sh
      - bash

    source: |
      aliyun oss logging --method get $bucket --region $region

    matchers:
      - type: word
        words:
          - '<LoggingEnabled>'
          - '<TargetBucket></TargetBucket>'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'bucket + " Access Logging for OSS Buckets is Disabled "'
# digest: 490a0046304402202c7db531327c5aa97814ff449d8796b0520264e13d531fcebdf3e90d64252cb60220045d1db959712237219b389022dbaabf1bcb023ca5151e5539546aad2819d8c7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_access-logoss-disabled-access-logging-for-oss-buckets-disabled.yaml`](../../pocs/2025/2025_access-logoss-disabled-access-logging-for-oss-buckets-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/access-logoss-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/enable-bucket-access-logging.html
- https://www.alibabacloud.com/help/en/cloud-config/latest/oss-bucket-logging-enabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-logging-policies/ensure-alibaba-cloud-oss-bucket-has-access-logging-enabled
- https://orca.security/resources/blog/alicloud-oss-bucket-without-access-logging/
