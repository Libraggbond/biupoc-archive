---
title: 'iam-db-auth: IAM Database Authentication'
cve: ''
severity: 中危
type: ''
vendor: ''
product: IAM Database Authentication
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/iam-db-auth.yaml
biupoc_url: https://poc.biu.life/ti/DlgYgsrUWv2u3wPzqq91rYMJkiW4dwcfIz_Z2b9STRUxvEErcoYEvzE0khOcV_f_2JCyg_59sZPe_Z8Nq_mB
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.Connecting.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.Enabling.html
- https://repost.aws/articles/ARdJlv-4YaSy6DzX3vVaRI9g/launch-announcement-amazon-rds-now-provides-visibility-into-iam-db-authentication-metrics-and-logs
- https://skildops.com/blog/secure-database-authentication-using-aws-iam
- https://mafiaguy.medium.com/a-comprehensive-guide-to-iam-authentication-for-amazon-rds-instances-b1ac96c52233
- https://oneuptime.com/blog/post/2026-02-12-rds-iam-database-authentication/view
- https://repost.aws/knowledge-center/users-connect-rds-iam
- https://github.com/duplocloud/docs/blob/main/automation-platform/overview/aws-services/database/rds-database/iam-authentication.md
- https://www.linkedin.com/pulse/connect-your-rds-using-iam-db-authentication-aws-itechnotion-d3y7f
---

# iam-db-auth: IAM Database Authentication

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DlgYgsrUWv2u3wPzqq91rYMJkiW4dwcfIz_Z2b9STRUxvEErcoYEvzE0khOcV_f_2JCyg_59sZPe_Z8Nq_mB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：IAM Database Authentication
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure IAM Database Authentication is enabled for RDS instances, allowing IAM service to manage database access, thereby removing the need to store user credentials within database configurations.

## PoC

```yaml
id: iam-db-auth
info:
  name: IAM Database Authentication
  author: princechaddha
  severity: medium
  description: |
    Ensure IAM Database Authentication is enabled for RDS instances, allowing IAM service to manage database access, thereby removing the need to store user credentials within database configurations.
  impact: |
    Without IAM Database Authentication, database credentials need to be managed internally, increasing the risk of credential leakage and unauthorized access.
  remediation: |
    Enable IAM Database Authentication for MySQL and PostgreSQL RDS database instances to leverage IAM for secure, token-based access control.
  reference:
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html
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
      aws rds describe-db-instances --region $region --output json --query 'DBInstances[?Engine==`mysql` || Engine==`postgres`].DBInstanceIdentifier | []'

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
         aws rds describe-db-instances --region $region --db-instance-identifier $db --query 'DBInstances[*].IAMDatabaseAuthenticationEnabled'

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - '"Database Authentication feature is not enabled for RDS database instance " + db'
# digest: 490a00463044022063a51b81cf2a6f80f3a19a3ba2fea4cfcf0b107e6ed3e318130da0eb34af064b02203e3ed181443111e2a118232b3346491f33c28f61d82cd86f3751558da9570d50:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iam-db-auth-iam-database-authentication.yaml`](../../pocs/2025/2025_iam-db-auth-iam-database-authentication.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/iam-db-auth.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.Connecting.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.Enabling.html
- https://repost.aws/articles/ARdJlv-4YaSy6DzX3vVaRI9g/launch-announcement-amazon-rds-now-provides-visibility-into-iam-db-authentication-metrics-and-logs
- https://skildops.com/blog/secure-database-authentication-using-aws-iam
- https://mafiaguy.medium.com/a-comprehensive-guide-to-iam-authentication-for-amazon-rds-instances-b1ac96c52233
- https://oneuptime.com/blog/post/2026-02-12-rds-iam-database-authentication/view
- https://repost.aws/knowledge-center/users-connect-rds-iam
- https://github.com/duplocloud/docs/blob/main/automation-platform/overview/aws-services/database/rds-database/iam-authentication.md
- https://www.linkedin.com/pulse/connect-your-rds-using-iam-db-authentication-aws-itechnotion-d3y7f
