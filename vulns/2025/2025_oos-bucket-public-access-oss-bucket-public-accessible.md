---
title: 'oos-bucket-public-access: OSS Bucket Public Accessible'
cve: ''
severity: 高危
type: ''
vendor: ''
product: OSS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/oos-bucket-public-access.yaml
biupoc_url: https://poc.biu.life/ti/a8EIyVyexAtmC8T3S_y7FybKra24elAfXO5C2MOBOUwh4ISZ2l21tKzq5i5p3flVo2F-7Ong77O8NorHIHI8bj61-Tc
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cloud/oos-bucket-public-access.yaml
---

# oos-bucket-public-access: OSS Bucket Public Accessible

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a8EIyVyexAtmC8T3S_y7FybKra24elAfXO5C2MOBOUwh4ISZ2l21tKzq5i5p3flVo2F-7Ong77O8NorHIHI8bj61-Tc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：OSS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Object Storage Service (OSS) buckets are not publicly accessible to the Internet in order to protect against unauthorized access. Allowing public, anonymous access through bucket ACLs and bucket policies gives everyone the ability to access bucket contents.

## PoC

```yaml
id: oos-bucket-public-access

info:
  name: OSS Bucket Public Accessible
  author: DhiyaneshDK
  severity: high
  description: |
    Ensure that your Object Storage Service (OSS) buckets are not publicly accessible to the Internet in order to protect against unauthorized access. Allowing public, anonymous access through bucket ACLs and bucket policies gives everyone the ability to access bucket contents.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/publicly-accessible-oss-bucket.html
    - https://www.alibabacloud.com/help/en/oss/user-guide/block-public-access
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
      aliyun oss stat $bucket --region $region

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'private'
        negative: true

      - type: word
        words:
          - 'public-read'
          - 'public-read-write'
        condition: or

    extractors:
      - type: dsl
        dsl:
          - 'bucket + " OSS Bucket is Public Accessible "'
# digest: 4b0a00483046022100ebe3f235d7b322069926037bb46627b158f4c3aaef6fce8f53d5b7796c00d1f6022100a423932d5a987382196d74de46a97ba1dcb4b25980a28181945ee69c70512e45:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_oos-bucket-public-access-oss-bucket-public-accessible.yaml`](../../pocs/2025/2025_oos-bucket-public-access-oss-bucket-public-accessible.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/oos-bucket-public-access.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cloud/oos-bucket-public-access.yaml
