---
title: 'rds-backup-enable: RDS Automated Backup Check'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RDS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-backup-enable.yaml
biupoc_url: https://poc.biu.life/ti/II7atpPR1Rw4I8xK8JH4WK8DuAiVu8-K4WBd15f4-JNiV61HMcpSyQR_-WVG-JrPiJmrDmV_1S0DDpptD_K7ibEW
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.Enabling.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/AutomatedBackups.Replicating.Enable.html
- https://jbrewinthecloud.medium.com/step-by-step-automated-backup-and-monitoring-for-rds-b3d420014377
- https://repost.aws/knowledge-center/view-rds-backups-across-consoles
- https://oneuptime.com/blog/post/2026-02-12-setup-rds-automated-backups-snapshots/view
- https://dev.to/imsushant12/backup-and-recovery-with-amazon-rds-automated-backups-snapshots-and-pitr-31a7
- https://n2ws.com/blog/aws-cloud/rds-recovery
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/rds-sufficient-backup-retention-period.html
- https://docs.datadoghq.com/security/default_rules/def-000-u37/
- https://aws.amazon.com/rds/features/backup/
- https://www.youtube.com/watch?v=DeuC3hAwoYk
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html
---

# rds-backup-enable: RDS Automated Backup Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/II7atpPR1Rw4I8xK8JH4WK8DuAiVu8-K4WBd15f4-JNiV61HMcpSyQR_-WVG-JrPiJmrDmV_1S0DDpptD_K7ibEW) ｜ 归档时间：2026-12-09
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
id: rds-backup-enable
info:
  name: RDS Automated Backup Check
  author: princechaddha
  severity: high
  description: |
    Ensure that your Amazon RDS database instances have automated backups enabled for point-in-time recovery.
  impact: |
    Lack of automated backups can lead to data loss in case of accidental deletion or database corruption.
  remediation: |
    Enable automated backups for RDS instances by setting the backup retention period to a value other than 0.
  reference:
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html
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
         aws rds describe-db-instances --region $region --db-instance-identifier $db --query 'DBInstances[*].BackupRetentionPeriod'

    matchers:
      - type: word
        words:
          - '0'

    extractors:
      - type: dsl
        dsl:
          - '"Automated backups are not enabled for " + db + " RDS database instance"'
# digest: 490a004630440220268da23a706ca9cdb3255c733067470a672223cb5e38b2630a9a1dcc0679f5d10220714233c214952bbedd861c5dcd55086a08fbe70db5dd9a8951847e58a9addfed:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-backup-enable-rds-automated-backup-check.yaml`](../../pocs/2025/2025_rds-backup-enable-rds-automated-backup-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-backup-enable.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.Enabling.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/AutomatedBackups.Replicating.Enable.html
- https://jbrewinthecloud.medium.com/step-by-step-automated-backup-and-monitoring-for-rds-b3d420014377
- https://repost.aws/knowledge-center/view-rds-backups-across-consoles
- https://oneuptime.com/blog/post/2026-02-12-setup-rds-automated-backups-snapshots/view
- https://dev.to/imsushant12/backup-and-recovery-with-amazon-rds-automated-backups-snapshots-and-pitr-31a7
- https://n2ws.com/blog/aws-cloud/rds-recovery
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/rds-sufficient-backup-retention-period.html
- https://docs.datadoghq.com/security/default_rules/def-000-u37/
- https://aws.amazon.com/rds/features/backup/
- https://www.youtube.com/watch?v=DeuC3hAwoYk
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html
