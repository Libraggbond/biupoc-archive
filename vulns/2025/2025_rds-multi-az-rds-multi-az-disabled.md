---
title: 'rds-multi-az: RDS Multi-AZ - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: RDS Multi-AZ
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-multi-az.yaml
biupoc_url: https://poc.biu.life/ti/DwMVj97qTcTaFzW1vurFVTJzZIrIl3n5SJ0V6Dt5cCkoXlb1vXZWpRans-x4kbv5orhcVSBQgQE-
references:
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html
- https://www.stream.security/rules/ensure-rds-instances-have-multi-az-disabled-in-dev-environments
- https://cloud-kb.sentinelone.com/rds-multiple-az-disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/general-73
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/cloudformation/aws/rds_multi_az_deployment_disabled/
- https://hub.guardrails.turbot.com/mods/aws/actions/aws-rds/dbInstanceDisableMultiAz
- https://www.nops.io/enable-multi-az-for-rds-instances/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/rds-multi-az.html
- https://repost.aws/questions/QUvBO-r7l4QpmwRTJ3ANC-jw/why-can-t-i-select-a-multi-az-db-instance-when-purchasing-reserved-instances
---

# rds-multi-az: RDS Multi-AZ - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DwMVj97qTcTaFzW1vurFVTJzZIrIl3n5SJ0V6Dt5cCkoXlb1vXZWpRans-x4kbv5orhcVSBQgQE-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：RDS Multi-AZ
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon RDS instances are using the Multi-AZ deployment configuration for high availability and automatic failover support, fully managed by AWS.

## PoC

```yaml
id: rds-multi-az

info:
  name: RDS Multi-AZ - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that your Amazon RDS instances are using the Multi-AZ deployment configuration for high availability and automatic failover support, fully managed by AWS.
  impact: |
    The RDS instance lacks high availability and failover support, increasing the risk of downtime during instance failures or maintenance events.
  remediation: |
    Enable Multi-AZ deployment for the RDS instance in the AWS Management Console, CLI, or API to enhance availability and automatic failover.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/RDS/rds-multi-az.html
    - http://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html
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
      aws rds describe-db-instances --region $region --output json --query 'DBInstances[*].DBInstanceIdentifier'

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
        aws rds describe-db-instances --region $region --db-instance-identifier $dbcluster --query 'DBInstances[*].MultiAZ'

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - 'dbcluster + " RDS Multi-AZ is Disabled"'
# digest: 4a0a00473045022057b4f9fbb8844e06ba1d04ceea13f9d7d96a04c0b9a1bd9875e0d315a3e15e00022100debbbf8284e93334dca6c1b12d2a81d3bceecb75379c840dea06fa2faee0fbc4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-multi-az-rds-multi-az-disabled.yaml`](../../pocs/2025/2025_rds-multi-az-rds-multi-az-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-multi-az.yaml
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html
- https://www.stream.security/rules/ensure-rds-instances-have-multi-az-disabled-in-dev-environments
- https://cloud-kb.sentinelone.com/rds-multiple-az-disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/general-73
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/cloudformation/aws/rds_multi_az_deployment_disabled/
- https://hub.guardrails.turbot.com/mods/aws/actions/aws-rds/dbInstanceDisableMultiAz
- https://www.nops.io/enable-multi-az-for-rds-instances/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/rds-multi-az.html
- https://repost.aws/questions/QUvBO-r7l4QpmwRTJ3ANC-jw/why-can-t-i-select-a-multi-az-db-instance-when-purchasing-reserved-instances
