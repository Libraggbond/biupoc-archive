---
title: 'rds-log-export-disabled: RDS Log Exports - Disabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: RDS Log Exports
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-log-export-disabled.yaml
biupoc_url: https://poc.biu.life/ti/KS7qHIBXfaNcxgrlGpyzUu38tv_wmxVBK9PR0r3fA_KjAXyXYHpBD0-5fU_iiGKGUIVuennEePv4wDWu7itV__KR
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-log-export-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/scrt/sitecore-nuclei-exploit/blob/main/.new-additions
- https://support.cloudfix.com/article/128229-rds-disable-cloudwatch-log-export
- https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_CloudwatchLogsExportConfiguration.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.Procedural.UploadtoCloudWatch.html
---

# rds-log-export-disabled: RDS Log Exports - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KS7qHIBXfaNcxgrlGpyzUu38tv_wmxVBK9PR0r3fA_KjAXyXYHpBD0-5fU_iiGKGUIVuennEePv4wDWu7itV__KR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：RDS Log Exports
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon RDS database instances have the Log Exports feature enabled in order to publish database log events directly to CloudWatch Logs.

## PoC

```yaml
id: rds-log-export-disabled

info:
  name: RDS Log Exports - Disabled
  author: DhiyaneshDK
  severity: low
  description: |
    Ensure that your Amazon RDS database instances have the Log Exports feature enabled in order to publish database log events directly to CloudWatch Logs.
  impact: |
    Critical database logs are not exported, limiting visibility into performance issues, security events, and troubleshooting capabilities.
  remediation: |
    Enable RDS log exports in the AWS Management Console or via CLI/API by configuring the desired logs (e.g., slow query, general, error logs) for export to CloudWatch.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/RDS/log-exports.html
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.html
  tags: cloud,devops,aws,amazon,rds,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let DBClusterIdentifier of iterate(template.dbclusters)){
    set("dbcluster", DBClusterIdentifier)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws rds describe-db-instances --region $region --output table --query 'DBInstances[?Engine==`mysql` || Engine==`aurora-mysql` || Engine==`mariadb`].DBInstanceIdentifier | []' --output json

    extractors:
      - type: json
        name: dbclusters
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash

    source: |
        aws rds describe-db-instances --region $region --db-instance-identifier $dbcluster --query 'DBInstances[*].EnabledCloudwatchLogsExports' --output json

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'dbcluster + " RDS Log Exports is Disabled"'
# digest: 4b0a00483046022100ff5305d98e5706c910b91e026ac4a447d834665d2a673e23444625f09824ea70022100fb2ce3504e802d1d71e587eb957b2da1b6b9449078ddcd21c0f74a33f9ce8823:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-log-export-disabled-rds-log-exports-disabled.yaml`](../../pocs/2025/2025_rds-log-export-disabled-rds-log-exports-disabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-log-export-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/scrt/sitecore-nuclei-exploit/blob/main/.new-additions
- https://support.cloudfix.com/article/128229-rds-disable-cloudwatch-log-export
- https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_CloudwatchLogsExportConfiguration.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.Procedural.UploadtoCloudWatch.html
