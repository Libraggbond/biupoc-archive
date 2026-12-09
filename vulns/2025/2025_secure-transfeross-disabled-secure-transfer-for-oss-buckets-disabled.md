---
title: 'secure-transfeross-disabled: Secure Transfer for OSS Buckets - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Secure Transfer for OSS Buckets
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/secure-transfeross-disabled.yaml
biupoc_url: https://poc.biu.life/ti/mVQZHVxxAzdr9L-9b2nZQpOUV2A9YA-p9CSSDKsRecmyb6IglpqSiz0EKOR0CYEsDTiMtY-QTe3dg6lTFDtvsPpmlWe64du6p-luipg8iAyL
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/enable-secure-transfer.html
- https://hub.prowler.com/check/oss_bucket_secure_transport_enabled
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/alicloud/oss_bucket_transfer_acceleration_disabled/
---

# secure-transfeross-disabled: Secure Transfer for OSS Buckets - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mVQZHVxxAzdr9L-9b2nZQpOUV2A9YA-p9CSSDKsRecmyb6IglpqSiz0EKOR0CYEsDTiMtY-QTe3dg6lTFDtvsPpmlWe64du6p-luipg8iAyL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Secure Transfer for OSS Buckets
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Disabling secure transfer (HTTPS) for OSS buckets exposes data to potential interception. It is recommended to enable HTTPS to ensure encrypted communication and data security.

## PoC

```yaml
id: secure-transfeross-disabled

info:
  name: Secure Transfer for OSS Buckets - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Disabling secure transfer (HTTPS) for OSS buckets exposes data to potential interception. It is recommended to enable HTTPS to ensure encrypted communication and data security.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/enable-secure-transfer.html
    - https://www.alibabacloud.com/help/en/oss/user-guide/use-bucket-policy-to-grant-permission-to-access-oss/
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
          - '"acs:SecureTransport":'
        negative: true

      - type: word
        words:
          - '"Resource":'
          - '"Principal":'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'bucket + " Secure Transfer for OSS Buckets "'
# digest: 490a0046304402205263fc71592240b51cc863e754efcf1a93e92cc10fa959cceb7c060facf15380022062ca3fc3027d327ed1902e208f39a88b57e8023b1869dcad5588940663145872:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_secure-transfeross-disabled-secure-transfer-for-oss-buckets-disabled.yaml`](../../pocs/2025/2025_secure-transfeross-disabled-secure-transfer-for-oss-buckets-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/secure-transfeross-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/enable-secure-transfer.html
- https://hub.prowler.com/check/oss_bucket_secure_transport_enabled
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/alicloud/oss_bucket_transfer_acceleration_disabled/
