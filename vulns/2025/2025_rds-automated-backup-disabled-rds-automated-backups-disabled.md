---
title: 'rds-automated-backup-disabled: RDS Automated Backups - Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RDS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-automated-backup-disabled.yaml
biupoc_url: https://poc.biu.life/ti/HDuW7nH1FVJvUpTazus3bSHBswVhF5d-mhYvUUpu5bMBbxU-xbddeOfFjbiMynTUnJV9mIa5HMupjT_vs9Nyuky5z9lww13g
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.Enabling.html
- https://orca.security/resources/blog/rds-database-instance-has-automated-backups-disabled/
- https://cloud-kb.sentinelone.com/migration/rds-automated-backups-disabled
- https://stackoverflow.com/questions/64881427/rds-automated-snapshots-with-backups-disabled
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/rds_with_backup_disabled/
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/rds/rds-automated-backups.md
- https://posturio.net/seo/rds-backup-disabled.html
- https://repost.aws/questions/QUT_wyfSUdTvSsUflJsSTnVw/disable-automatic-backups-in-rds-and-efs
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html
---

# rds-automated-backup-disabled: RDS Automated Backups - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HDuW7nH1FVJvUpTazus3bSHBswVhF5d-mhYvUUpu5bMBbxU-xbddeOfFjbiMynTUnJV9mIa5HMupjT_vs9Nyuky5z9lww13g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RDS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon RDS database instances have automated backups enabled for point-in-time recovery.

## PoC

```yaml
id: rds-automated-backup-disabled

info:
  name: RDS Automated Backups - Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    Ensure that your Amazon RDS database instances have automated backups enabled for point-in-time recovery.
  impact: |
    Data loss risk increases, as the RDS instance cannot be automatically restored to a previous state in case of failure or accidental deletion.
  remediation: |
    Enable automated backups for the RDS instance in the AWS Management Console, CLI, or API to ensure regular, automatic backups are created and retained.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/RDS/rds-automated-backups-enabled.html
    - http://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html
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
      aws rds describe-db-instances --region $region --query 'DBInstances[*].DBInstanceIdentifier' --output json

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
        aws rds describe-db-instances --region $region --db-instance-identifier $dbcluster --query 'DBInstances[*].BackupRetentionPeriod' --output json

    matchers:
      - type: word
        words:
          - '0'

    extractors:
      - type: dsl
        dsl:
          - 'dbcluster + " RDS Automated Backups is Disabled"'
# digest: 4b0a00483046022100bbabde54e7c69ff58d74f3607515133c7bae3f6fc8f39b003a6338e746058a54022100af2c3fd24f23f2961b7734b6ab86da6edd685bb715b0aa3533a2819cb8566792:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-automated-backup-disabled-rds-automated-backups-disabled.yaml`](../../pocs/2025/2025_rds-automated-backup-disabled-rds-automated-backups-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-automated-backup-disabled.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.Enabling.html
- https://orca.security/resources/blog/rds-database-instance-has-automated-backups-disabled/
- https://cloud-kb.sentinelone.com/migration/rds-automated-backups-disabled
- https://stackoverflow.com/questions/64881427/rds-automated-snapshots-with-backups-disabled
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/rds_with_backup_disabled/
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/rds/rds-automated-backups.md
- https://posturio.net/seo/rds-backup-disabled.html
- https://repost.aws/questions/QUT_wyfSUdTvSsUflJsSTnVw/disable-automatic-backups-in-rds-and-efs
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html
