---
title: 'rds-gp-ssd-usage: RDS General Purpose SSD Usage'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RDS General Purpose SSD Usage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-gp-ssd-usage.yaml
biupoc_url: https://poc.biu.life/ti/id62z9iBBXukJedMCKXVcHCDDF6OB7kWJYjBl2oZ3WBbVHBd6K9bMtFb7Lpzg1jat6HgcfPUs1CSGuMs1LhPPVlXg9xQ
references:
- https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html
- https://kaloscloud.io/knowledgebase/aws/RDS_General_Purpose_SSD
- https://medium.com/@yehorfedorov/navigating-i-o-challenges-in-aws-rds-a-deep-dive-into-ssd-storage-and-performance-solutions-ca307bcabb52
- https://www.reddit.com/r/aws/comments/ytnla0/amazon_rds_now_supports_new_general_purpose_gp3/
- https://gitcode.com/GitHub_Trending/nu/nuclei-templates/tree/bac0dcc8cdebfde302f7a5c44d33d825bb166702/cloud/aws/rds
- https://medium.com/trendfingers/understanding-the-different-types-of-amazon-rds-instance-storage-magnetic-general-purpose-ssd-12976aa5d737
- https://stackoverflow.com/questions/39247580/aws-rds-mysql-general-purpose-ssd-vs-magnetic
- https://www.stream.security/rules/ensure-rds-instances-are-using-general-purpose-ssd-storage-and-not-provisioned-iops-ssd-storage
- https://aws.amazon.com/about-aws/whats-new/2014/10/09/amazon-rds-now-supports-general-purpose-ssd-storage/
- https://notes.kodekloud.com/docs/AWS-RDS/RDS-Architecture-and-Concepts/AWS-RDS-Storage/page
---

# rds-gp-ssd-usage: RDS General Purpose SSD Usage

> 数据来源：[BiuPoC](https://poc.biu.life/ti/id62z9iBBXukJedMCKXVcHCDDF6OB7kWJYjBl2oZ3WBbVHBd6K9bMtFb7Lpzg1jat6HgcfPUs1CSGuMs1LhPPVlXg9xQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RDS General Purpose SSD Usage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon RDS instances use General Purpose SSDs for cost-effective storage suitable for a wide range of workloads, except for applications needing over 10000 IOPS or 160 MiB/s throughput.

## PoC

```yaml
id: rds-gp-ssd-usage
info:
  name: RDS General Purpose SSD Usage
  author: princechaddha
  severity: high
  description: |
    Ensure Amazon RDS instances use General Purpose SSDs for cost-effective storage suitable for a wide range of workloads, except for applications needing over 10000 IOPS or 160 MiB/s throughput.
  impact: |
    Using Provisioned IOPS SSDs when not required can significantly increase AWS costs without providing necessary performance benefits.
  remediation: |
    Convert RDS instances from Provisioned IOPS to General Purpose SSDs to optimize costs without sacrificing I/O performance for most database workloads.
  reference:
    - https://aws.amazon.com/rds/features/storage/
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,rds,aws-cloud-config
variables:
  region: "ap-northeast-1"

flow: |
  code(1)
  for(let DBInstances of iterate(template.instances)){
    set("db", DBInstances)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws rds describe-db-instances --region $region --output json --query 'DBInstances[*].DBInstanceIdentifier'

    extractors:
      - type: json
        name: instances
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws rds describe-db-instances --region $region --db-instance-identifier $db --query 'DBInstances[*].StorageType'

    matchers:
      - type: word
        words:
          - 'io1'

    extractors:
      - type: dsl
        dsl:
          - 'db + " RDS instance uses Provisioned IOPS SSD, not the most cost-effective storage"'
# digest: 490a0046304402206daa7e0be96e02cde1a9c838e4988df6965d0d6e4cdcd6b920a30793a97f568702207f9dfd3e4cb0011b1fa9001bc46f38956ca597d3a4a1f1594a0873d4bcb95e04:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-gp-ssd-usage-rds-general-purpose-ssd-usage.yaml`](../../pocs/2025/2025_rds-gp-ssd-usage-rds-general-purpose-ssd-usage.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-gp-ssd-usage.yaml
- https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html
- https://kaloscloud.io/knowledgebase/aws/RDS_General_Purpose_SSD
- https://medium.com/@yehorfedorov/navigating-i-o-challenges-in-aws-rds-a-deep-dive-into-ssd-storage-and-performance-solutions-ca307bcabb52
- https://www.reddit.com/r/aws/comments/ytnla0/amazon_rds_now_supports_new_general_purpose_gp3/
- https://gitcode.com/GitHub_Trending/nu/nuclei-templates/tree/bac0dcc8cdebfde302f7a5c44d33d825bb166702/cloud/aws/rds
- https://medium.com/trendfingers/understanding-the-different-types-of-amazon-rds-instance-storage-magnetic-general-purpose-ssd-12976aa5d737
- https://stackoverflow.com/questions/39247580/aws-rds-mysql-general-purpose-ssd-vs-magnetic
- https://www.stream.security/rules/ensure-rds-instances-are-using-general-purpose-ssd-storage-and-not-provisioned-iops-ssd-storage
- https://aws.amazon.com/about-aws/whats-new/2014/10/09/amazon-rds-now-supports-general-purpose-ssd-storage/
- https://notes.kodekloud.com/docs/AWS-RDS/RDS-Architecture-and-Concepts/AWS-RDS-Storage/page
