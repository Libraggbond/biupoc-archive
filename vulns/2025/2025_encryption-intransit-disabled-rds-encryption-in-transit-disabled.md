---
title: 'encryption-intransit-disabled: RDS Encryption in Transit - Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RDS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/encryption-intransit-disabled.yaml
biupoc_url: https://poc.biu.life/ti/QgvqT-fJcpqgU09YCt8aKZHXXMOZe9GULgSzejoRZRcv6sKvDyOnQBIKdGvMF4Lx1JHJ0Z5ETc1LQ5-7YtjlqCbTuMLyd5-LiVF3
references:
- https://projectdiscovery.io/blog/alibaba-cloud-nuclei-templates-v10-1-1-2
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/bc-aws-2-69
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/transport-encryption.html
- https://oneuptime.com/blog/post/2026-02-12-enable-rds-encryption-in-transit-ssl-tls/view
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html
- https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/advanced-security.html
- https://kloudle.com/blog/aws-rds-does-not-force-clients-to-connect-using-a-secure-transport-layer/
---

# encryption-intransit-disabled: RDS Encryption in Transit - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QgvqT-fJcpqgU09YCt8aKZHXXMOZe9GULgSzejoRZRcv6sKvDyOnQBIKdGvMF4Lx1JHJ0Z5ETc1LQ5-7YtjlqCbTuMLyd5-LiVF3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RDS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Encryption in transit for Alibaba Cloud RDS is disabled, exposing data transmission to potential interception and unauthorized access.

## PoC

```yaml
id: encryption-intransit-disabled

info:
  name: RDS Encryption in Transit - Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    Encryption in transit for Alibaba Cloud RDS is disabled, exposing data transmission to potential interception and unauthorized access.
  reference:
    - https://www.alibabacloud.com/help/en/rds/apsaradb-rds-for-mysql/configure-ssl-encryption-for-an-apsaradb-rds-for-mysql-instance
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RDS/enable-encryption-in-transit.html
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,alibaba-rds

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for(let DBInstanceId of iterate(template.dbinstanceid)){
    set("instance", DBInstanceId)
    code(2)
  }


self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun rds DescribeDBInstances --region $region

    extractors:
      - type: json
        name: dbinstanceid
        internal: true
        json:
          - '.Items.DBInstance[].DBInstanceId'

  - engine:
      - sh
      - bash

    source: |
      aliyun rds DescribeDBInstanceSSL --DBInstanceId $dbinstanceid --region $region

    matchers:
      - type: word
        words:
          - '"SSLEnabled": "No"'

    extractors:
      - type: dsl
        dsl:
          - 'instance + " RDS Encryption in Transit is Disabled "'
# digest: 4b0a004830460221008975c054537a43ffe8ff1465de493660483ef4e72f1f6a18862dfa18b710ca13022100d7e92bcb5bf853223af4bb77099236fe3789fbd45bb45b226ae878ac38c089ae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_encryption-intransit-disabled-rds-encryption-in-transit-disabled.yaml`](../../pocs/2025/2025_encryption-intransit-disabled-rds-encryption-in-transit-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/encryption-intransit-disabled.yaml
- https://projectdiscovery.io/blog/alibaba-cloud-nuclei-templates-v10-1-1-2
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/bc-aws-2-69
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/transport-encryption.html
- https://oneuptime.com/blog/post/2026-02-12-enable-rds-encryption-in-transit-ssl-tls/view
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html
- https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/advanced-security.html
- https://kloudle.com/blog/aws-rds-does-not-force-clients-to-connect-using-a-secure-transport-layer/
