---
title: 'limit-networkaccess-disabled: Limit Network Access to Selected Networks - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: limit network access disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/limit-networkaccess-disabled.yaml
biupoc_url: https://poc.biu.life/ti/FeAHqjGNFszcjFYLR4Y0NrrjtMyILTPVU4lKBBXe_mvokfKnJVXvlgMZ2SMtjY16LpHwCijmvgv_J6_3goPVSZEzFLESHWaeIQdMs5IOdl1zQm7a0Q
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
---

# limit-networkaccess-disabled: Limit Network Access to Selected Networks - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FeAHqjGNFszcjFYLR4Y0NrrjtMyILTPVU4lKBBXe_mvokfKnJVXvlgMZ2SMtjY16LpHwCijmvgv_J6_3goPVSZEzFLESHWaeIQdMs5IOdl1zQm7a0Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：limit network access disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Limit Network Access to Selected Networks in Alibaba OSS allows you to restrict access to your object storage service (OSS) to specific IP addresses or IP ranges, enhancing security by ensuring that only trusted networks can interact with your data."

## PoC

```yaml
id: limit-networkaccess-disabled

info:
  name: Limit Network Access to Selected Networks - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Limit Network Access to Selected Networks in Alibaba OSS allows you to restrict access to your object storage service (OSS) to specific IP addresses or IP ranges, enhancing security by ensuring that only trusted networks can interact with your data."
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
      aliyun oss bucket-policy --method get $bucket --region $region

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"IpAddress":'
          - '"acs:SourceIp":'
        negative: true

      - type: word
        words:
          - '"Principal":'
          - '"Resource":'
          - '"Action":'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'bucket + " Limit Network Access to Selected Networks is Disabled "'
# digest: 4a0a0047304502207e35a18d8164528de48029765a8fe55797af61fff934bb5d0b18d47fed41ae9a022100fab60e8b59b6a61f40ea8a69ca9b3e268c81ece8809a37425fc72b11ac7bc5ac:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_limit-networkaccess-disabled-limit-network-access-to-selected-networks-disabled.yaml`](../../pocs/2025/2025_limit-networkaccess-disabled-limit-network-access-to-selected-networks-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/limit-networkaccess-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
