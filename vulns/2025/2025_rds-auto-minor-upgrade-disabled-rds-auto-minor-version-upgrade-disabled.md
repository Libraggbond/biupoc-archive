---
title: 'rds-auto-minor-upgrade-disabled: RDS Auto Minor Version Upgrade - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: RDS Auto Minor Version Upgrade
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-auto-minor-upgrade-disabled.yaml
biupoc_url: https://poc.biu.life/ti/UuYHcrltehdLjdjpjQ-Akohz7SBBnTi_9VmrM__rO3yEVbqFn-PhEwJKAoejYpPDa1PRxfljQqwXdvffpiHxrfXfq9M9Dab7pz_2epNEeSvaO2qZ-mI
references:
- https://docs.aws.amazon.com/config/latest/developerguide/rds-automatic-minor-version-upgrade-enabled.html
- https://repost.aws/articles/ARZFO9SPbbS0Cv3GddKZJcug/rds-database-upgraded-and-restarted-automatically-despite-having-auto-minor-version-upgrade-disabled
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.MySQL.Minor.html
- https://repost.aws/questions/QUjNuzEsPWS3eWSYZmYMhsfQ/rds-instance-upgraded-when-auto-minor-version-upgrade-is-disabled
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html
- https://compliance.tf/docs/controls/aws/rds_db_instance_automatic_minor_version_upgrade_enabled/
- https://tymik.me/rds-auto-minor-version-upgrade-does-not-work-as-you-could-probably-expect
- https://stackoverflow.com/questions/75740579/what-happens-when-auto-minor-version-for-postgres-is-disabled-and-maintenance-wi
- https://serverfault.com/questions/1077339/will-critical-security-updates-get-applied-even-with-auto-minor-version-upgrade
- https://www.amazonaws.cn/en/new/2018/amazon-rds-enhances-auto-minor-version-upgrades/
---

# rds-auto-minor-upgrade-disabled: RDS Auto Minor Version Upgrade - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UuYHcrltehdLjdjpjQ-Akohz7SBBnTi_9VmrM__rO3yEVbqFn-PhEwJKAoejYpPDa1PRxfljQqwXdvffpiHxrfXfq9M9Dab7pz_2epNEeSvaO2qZ-mI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：RDS Auto Minor Version Upgrade
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon RDS database instances have the Auto Minor Version Upgrade flag enabled in order to receive automatically minor engine upgrades during the specified maintenance window.

## PoC

```yaml
id: rds-auto-minor-upgrade-disabled

info:
  name: RDS Auto Minor Version Upgrade - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that your Amazon RDS database instances have the Auto Minor Version Upgrade flag enabled in order to receive automatically minor engine upgrades during the specified maintenance window.
  impact: |
    The RDS instance may miss critical security patches and minor feature updates, increasing vulnerability to security risks and bugs.
  remediation: |
    Enable auto minor version upgrades for the RDS instance through the AWS Management Console, CLI, or API to ensure timely application of security patches and updates.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/RDS/rds-auto-minor-version-upgrade.html
    - http://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html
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
      aws rds describe-db-instances --region $region --output json --query 'DBInstances[?Engine==`mysql` || Engine==`postgres`].DBInstanceIdentifier | []' --output json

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
        aws rds describe-db-instances --region $region --db-instance-identifier $dbcluster --query 'DBInstances[*].AutoMinorVersionUpgrade' --output json

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - 'dbcluster + " RDS Auto Minor Version Upgrade is Disabled"'
# digest: 490a0046304402207400d5163809ce8d3a2f2d31cfcb0d40177341f3eab12604df5afd272f5091c60220302d6c35d425a46e3a365984ef9b7258c3611883d532b4c71569aa05b4251787:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-auto-minor-upgrade-disabled-rds-auto-minor-version-upgrade-disabled.yaml`](../../pocs/2025/2025_rds-auto-minor-upgrade-disabled-rds-auto-minor-version-upgrade-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-auto-minor-upgrade-disabled.yaml
- https://docs.aws.amazon.com/config/latest/developerguide/rds-automatic-minor-version-upgrade-enabled.html
- https://repost.aws/articles/ARZFO9SPbbS0Cv3GddKZJcug/rds-database-upgraded-and-restarted-automatically-despite-having-auto-minor-version-upgrade-disabled
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.MySQL.Minor.html
- https://repost.aws/questions/QUjNuzEsPWS3eWSYZmYMhsfQ/rds-instance-upgraded-when-auto-minor-version-upgrade-is-disabled
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html
- https://compliance.tf/docs/controls/aws/rds_db_instance_automatic_minor_version_upgrade_enabled/
- https://tymik.me/rds-auto-minor-version-upgrade-does-not-work-as-you-could-probably-expect
- https://stackoverflow.com/questions/75740579/what-happens-when-auto-minor-version-for-postgres-is-disabled-and-maintenance-wi
- https://serverfault.com/questions/1077339/will-critical-security-updates-get-applied-even-with-auto-minor-version-upgrade
- https://www.amazonaws.cn/en/new/2018/amazon-rds-enhances-auto-minor-version-upgrades/
