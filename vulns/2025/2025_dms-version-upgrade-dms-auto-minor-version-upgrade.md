---
title: 'dms-version-upgrade: DMS Auto Minor Version Upgrade'
cve: ''
severity: 中危
type: ''
vendor: ''
product: DMS Auto Minor Version Upgrade
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/dms/dms-version-upgrade.yaml
biupoc_url: https://poc.biu.life/ti/RCESEGC6lASkcf-Fb-fW5M_gdN1nab2t1ZP86CKn3ZzCZVw2rDy341k9Qod5-Y4E2pbxHYgn6qGJIbLDYA7MUOa8
references:
- https://docs.aws.amazon.com/config/latest/developerguide/dms-auto-minor-version-upgrade-check.html
- https://avd.aquasec.com/misconfig/aws/dms/dms-auto-minor-version-upgrade/
- https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.Modifying.html
- https://repost.aws/knowledge-center/dms-engine-version-upgrade
- https://docs.datadoghq.com/security/default_rules/def-000-847/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-aws-dms-instance-receives-all-minor-updates-automatically
- https://hub.prowler.com/check/dms_instance_minor_version_upgrade_enabled
- https://www.stream.security/rules/ensure-database-migration-service-dms-replication-instances-have-auto-minor-version-upgrade-feature-enabled
- https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReleaseNotes.html
- https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.EngineVersions.html
---

# dms-version-upgrade: DMS Auto Minor Version Upgrade

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RCESEGC6lASkcf-Fb-fW5M_gdN1nab2t1ZP86CKn3ZzCZVw2rDy341k9Qod5-Y4E2pbxHYgn6qGJIbLDYA7MUOa8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：DMS Auto Minor Version Upgrade
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon Database Migration Service (DMS) replication instances have the Auto Minor Version Upgrade feature enabled in order to receive automatically minor engine upgrades.

## PoC

```yaml
id: dms-version-upgrade

info:
  name: DMS Auto Minor Version Upgrade
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that your Amazon Database Migration Service (DMS) replication instances have the Auto Minor Version Upgrade feature enabled in order to receive automatically minor engine upgrades.
  impact: |
    Not enabling DMS Auto Minor Version Upgrade can lead to running outdated database versions, increasing vulnerability to security risks and bugs, while missing out on performance improvements and new features provided in minor updates.
  remediation: |
    Enable DMS Auto Minor Version Upgrade to automatically apply minor version updates, ensuring your database is always up-to-date with the latest security patches, performance enhancements, and bug fixes.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/DMS/auto-minor-version-upgrade.html
    - https://docs.aws.amazon.com/cli/latest/reference/dms/index.html
  tags: cloud,devops,aws,amazon,dms,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let ReplicationInstances of iterate(template.replications)){
    set("replication", ReplicationInstances)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws dms describe-replication-instances --region $region --query "ReplicationInstances[*].ReplicationInstanceArn" --output json

    extractors:
      - type: json
        name: replications
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
        aws dms describe-replication-instances --region $region --filters Name=replication-instance-arn,Values=$replication --query "ReplicationInstances[*].AutoMinorVersionUpgrade" --output json

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"DMS Auto Minor Version Upgrade  " + replication + " not enabled"'
# digest: 4b0a00483046022100dd9841e17fd251664e804b43a5ec2e373b4ad37c3321cc3cd980f99ba6078953022100ad38fe36697b3715fd2e059494e8ebc86cc4161dd952eba8a2096a4d3943687d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dms-version-upgrade-dms-auto-minor-version-upgrade.yaml`](../../pocs/2025/2025_dms-version-upgrade-dms-auto-minor-version-upgrade.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/dms/dms-version-upgrade.yaml
- https://docs.aws.amazon.com/config/latest/developerguide/dms-auto-minor-version-upgrade-check.html
- https://avd.aquasec.com/misconfig/aws/dms/dms-auto-minor-version-upgrade/
- https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.Modifying.html
- https://repost.aws/knowledge-center/dms-engine-version-upgrade
- https://docs.datadoghq.com/security/default_rules/def-000-847/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-aws-dms-instance-receives-all-minor-updates-automatically
- https://hub.prowler.com/check/dms_instance_minor_version_upgrade_enabled
- https://www.stream.security/rules/ensure-database-migration-service-dms-replication-instances-have-auto-minor-version-upgrade-feature-enabled
- https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReleaseNotes.html
- https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.EngineVersions.html
