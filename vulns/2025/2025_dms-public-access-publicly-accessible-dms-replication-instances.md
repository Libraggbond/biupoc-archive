---
title: 'dms-public-access: Publicly Accessible DMS Replication Instances'
cve: ''
severity: 中危
type: ''
vendor: ''
product: dms public access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/dms/dms-public-access.yaml
biupoc_url: https://poc.biu.life/ti/4NWsB1wU5xVnt8Zpy_krybtZQ7bqCaF5lflFaGIWtfCBkqMfmRwawblYjcV_L7Ni1aixGJ-8tbxr7lz4em2o6JGXGXb-vPerJ0v0jFqkNw
references:
- https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.PublicPrivate.html
- https://repost.aws/knowledge-center/dms-disable-public-access
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/DMS/publicly-accessible.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/public-policies/public-13
- https://www.infracost.io/resources/finops-policies/aws-dms-consider-making-replication-instances-not-publicly-accessible
- https://docs.datadoghq.com/security/default_rules/def-000-oru/
- https://www.stream.security/rules/ensure-database-migration-service-dms-are-not-publicly-accessible
- https://www.clouddefense.ai/compliance-rules/aws-fs-practices/dms/dms-replication-not-public
- https://github.com/hashicorp/policy-library-pcidss-policy-set-for-aws-terraform/blob/main/docs/policies/dms-replication-instances-should-not-be-public.md
- https://docs.aws.amazon.com/securityhub/latest/userguide/dms-controls.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
---

# dms-public-access: Publicly Accessible DMS Replication Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4NWsB1wU5xVnt8Zpy_krybtZQ7bqCaF5lflFaGIWtfCBkqMfmRwawblYjcV_L7Ni1aixGJ-8tbxr7lz4em2o6JGXGXb-vPerJ0v0jFqkNw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：dms public access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon Database Migration Service (DMS) are not publicly accessible from the Internet in order to avoid exposing private data and minimize security risks.

## PoC

```yaml
id: dms-public-access

info:
  name: Publicly Accessible DMS Replication Instances
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that your Amazon Database Migration Service (DMS) are not publicly accessible from the Internet in order to avoid exposing private data and minimize security risks.
  impact: |
    Publicly accessible DMS replication instances expose your database to unauthorized access and potential attacks, increasing the risk of data breaches and compromising the security of sensitive information.
  remediation: |
    Restrict access to your DMS replication instances by configuring security groups and network access controls to allow connections only from trusted IP addresses and private subnets, ensuring that they are not publicly accessible.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/DMS/publicly-accessible.html
    - https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.html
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
        aws dms describe-replication-instances --region $region --filters Name=replication-instance-arn,Values=$replication --query "ReplicationInstances[*].PubliclyAccessible" --output json

    matchers:
      - type: word
        words:
          - "true"

    extractors:
      - type: dsl
        dsl:
          - '"DMS Replication Instances  " + replication + " Publicly Accessible"'
# digest: 490a00463044022000b131dbeae740f870eaff7231c7c569dd834c331f38ca46b0991820e3120d95022051094b7224aff719e7e8172873e5598d67fed8b026e4d82ee6370a9921f37230:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dms-public-access-publicly-accessible-dms-replication-instances.yaml`](../../pocs/2025/2025_dms-public-access-publicly-accessible-dms-replication-instances.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/dms/dms-public-access.yaml
- https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.PublicPrivate.html
- https://repost.aws/knowledge-center/dms-disable-public-access
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/DMS/publicly-accessible.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/public-policies/public-13
- https://www.infracost.io/resources/finops-policies/aws-dms-consider-making-replication-instances-not-publicly-accessible
- https://docs.datadoghq.com/security/default_rules/def-000-oru/
- https://www.stream.security/rules/ensure-database-migration-service-dms-are-not-publicly-accessible
- https://www.clouddefense.ai/compliance-rules/aws-fs-practices/dms/dms-replication-not-public
- https://github.com/hashicorp/policy-library-pcidss-policy-set-for-aws-terraform/blob/main/docs/policies/dms-replication-instances-should-not-be-public.md
- https://docs.aws.amazon.com/securityhub/latest/userguide/dms-controls.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
