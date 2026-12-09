---
title: 'transparent-encryption-disabled: Transparent Data Encryption - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: transparent encryption disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/transparent-encryption-disabled.yaml
biupoc_url: https://poc.biu.life/ti/Vn89__ydt8Vpke1R3ikiXYZDCDJxFgiYqMCHFtjigKCUpvIStemFJXV6Y_L72pI32l3HLKVABioND33qTlzqJv06FlG1bV7zeIrn
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/transparent-data-encryption?view=sql-server-ver17
- https://www.azadvertizer.net/azpolicyadvertizer/17k78e20-9358-41c9-923c-fb736d382a12.html
- https://learn.microsoft.com/en-us/answers/questions/73810/need-help-to-build-a-policy-to-deny-sql-database-t
- https://www.crowdstrike.com/en-us/blog/how-crowdstrike-detects-cloud-storage-misconfigurations/
- https://sqlstad.nl/posts/2025/ensuring-sql-server-compliance-with-bicep-and-azure-policy/
- https://en.wikipedia.org/wiki/Transparent_data_encryption
- https://www.databasejournal.com/ms-sql/how-to-enable-transparent-data-encryption/
---

# transparent-encryption-disabled: Transparent Data Encryption - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vn89__ydt8Vpke1R3ikiXYZDCDJxFgiYqMCHFtjigKCUpvIStemFJXV6Y_L72pI32l3HLKVABioND33qTlzqJv06FlG1bV7zeIrn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：transparent encryption disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Alibaba Cloud Transparent Data Encryption (TDE) is disabled, meaning sensitive data at rest is not encrypted automatically. This may expose the data to unauthorized access, compromising confidentiality and security.

## PoC

```yaml
id: transparent-encryption-disabled

info:
  name: Transparent Data Encryption - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Alibaba Cloud Transparent Data Encryption (TDE) is disabled, meaning sensitive data at rest is not encrypted automatically. This may expose the data to unauthorized access, compromising confidentiality and security.
  reference:
    - https://www.alibabacloud.com/help/en/rds/apsaradb-rds-for-postgresql/enable-tde-for-an-apsaradb-rds-for-postgresql-instance-and-use-tde
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RDS/enable-sql-database-tde.html
  metadata:
    max-request: 2
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,alibaba-rds

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for(let DBInstanceId of iterate(template.dbinstanceid)){
    set("dbinstanceid", DBInstanceId)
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
      aliyun rds DescribeDBInstanceTDE --DBInstanceId $dbinstanceid --region $region

    matchers:
      - type: word
        words:
          - '"TDEStatus": "Disabled"'

    extractors:
      - type: dsl
        dsl:
          - 'dbinstanceid + " Transparent Data Encryption is Disabled "'
# digest: 490a004630440220124e98dd4905cc95b3f61fe3ce77c32f5753feed8760539b76e8d8414dff15de02203f33711fafa6819d58182b4652d88435a1dabb7f4d7a93130ec81ef27116b5fc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_transparent-encryption-disabled-transparent-data-encryption-disabled.yaml`](../../pocs/2025/2025_transparent-encryption-disabled-transparent-data-encryption-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/transparent-encryption-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/transparent-data-encryption?view=sql-server-ver17
- https://www.azadvertizer.net/azpolicyadvertizer/17k78e20-9358-41c9-923c-fb736d382a12.html
- https://learn.microsoft.com/en-us/answers/questions/73810/need-help-to-build-a-policy-to-deny-sql-database-t
- https://www.crowdstrike.com/en-us/blog/how-crowdstrike-detects-cloud-storage-misconfigurations/
- https://sqlstad.nl/posts/2025/ensuring-sql-server-compliance-with-bicep-and-azure-policy/
- https://en.wikipedia.org/wiki/Transparent_data_encryption
- https://www.databasejournal.com/ms-sql/how-to-enable-transparent-data-encryption/
