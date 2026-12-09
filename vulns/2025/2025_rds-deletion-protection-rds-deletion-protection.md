---
title: 'rds-deletion-protection: RDS Deletion Protection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: rds
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-deletion-protection.yaml
biupoc_url: https://poc.biu.life/ti/lXf6-aihAyqcDDWm3uflej27dogJofLTZ6N8AKqyT8RecJAsitwc1yvBbKFANLL7JXiJVcVt-yr0
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_DeleteInstance.html
- https://aws.amazon.com/about-aws/whats-new/2018/09/amazon-rds-now-provides-database-deletion-protection/
- https://repost.aws/questions/QU2o4hJ6ZFQ0qFzlHgAS5DXg/how-to-disable-deletion-protection
- https://www.intelligentdiscovery.io/controls/rds/aws-rds-deletion-protection
- https://www.binadox.com/blog/binadox-article-instance-deletion-protection/
- https://docs.aws.amazon.com/config/latest/developerguide/rds-instance-deletion-protection-enabled.html
- https://sourcery.ai/vulnerabilities/aws-rds-deletion-protection-disabled
- https://tamnoon.io/wp-content/themes/astra-child/scp-explorer/rds-deletion-protection/
---

# rds-deletion-protection: RDS Deletion Protection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lXf6-aihAyqcDDWm3uflej27dogJofLTZ6N8AKqyT8RecJAsitwc1yvBbKFANLL7JXiJVcVt-yr0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：rds
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon RDS instances have Deletion Protection enabled to prevent accidental deletions.

## PoC

```yaml
id: rds-deletion-protection
info:
  name: RDS Deletion Protection
  author: princechaddha
  severity: high
  description: |
    Ensure Amazon RDS instances have Deletion Protection enabled to prevent accidental deletions.
  impact: |
    Without Deletion Protection, RDS instances can be inadvertently deleted, leading to potential data loss and service disruption.
  remediation: |
    Enable Deletion Protection for all Amazon RDS instances via the AWS Management Console or using the AWS CLI.
  reference:
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_DeleteInstance.html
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
         aws rds describe-db-instances --region $region --db-instance-identifier $db --query 'DBInstances[*].DeletionProtection' --output json

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - '"RDS Deletion protection feature is not enabled for RDS database instance " + db'
# digest: 4a0a00473045022018fbb94e0881e24fa32e1d836c422626ef525b7a589adcd55f2369a9c48dcf02022100e886ddd0c983785f04eb69bf4840dd572fd507ed675dc840713b6059a5d8d8c2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-deletion-protection-rds-deletion-protection.yaml`](../../pocs/2025/2025_rds-deletion-protection-rds-deletion-protection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-deletion-protection.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_DeleteInstance.html
- https://aws.amazon.com/about-aws/whats-new/2018/09/amazon-rds-now-provides-database-deletion-protection/
- https://repost.aws/questions/QU2o4hJ6ZFQ0qFzlHgAS5DXg/how-to-disable-deletion-protection
- https://www.intelligentdiscovery.io/controls/rds/aws-rds-deletion-protection
- https://www.binadox.com/blog/binadox-article-instance-deletion-protection/
- https://docs.aws.amazon.com/config/latest/developerguide/rds-instance-deletion-protection-enabled.html
- https://sourcery.ai/vulnerabilities/aws-rds-deletion-protection-disabled
- https://tamnoon.io/wp-content/themes/astra-child/scp-explorer/rds-deletion-protection/
