---
title: 'secret-rotation-interval: Secret Rotation Interval'
cve: ''
severity: 中危
type: ''
vendor: ''
product: secret-rotation-interval
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/secrets-manager/secret-rotation-interval.yaml
biupoc_url: https://poc.biu.life/ti/pltz5MhfXqmZV1kKsrebclGXnFu6KAauSPtsvBltxN-6-541m_g72V9fXexLsG4y09YQXpEnaj4HhbMj
references:
- https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html
- https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_schedule.html
- https://oneuptime.com/blog/post/2026-02-09-secret-rotation-external-secrets-refresh/view
- https://zaccharles.medium.com/how-secrets-manager-schedules-automatic-rotations-e9f5f50de8aa
- https://www.groundcover.com/learn/security/secret-rotation-how-it-works-challenges-best-practices
- https://docs.doppler.com/docs/secrets-rotation
- https://github.com/Azure/secrets-store-csi-driver-provider-azure/issues/606
- https://www.oasis.security/glossary/secret-rotation
- https://cloud.ibm.com/docs/secrets-manager?topic=secrets-manager-best-practices-rotate-secrets
- https://www.akeyless.io/secrets-management-glossary/secret-rotation/
---

# secret-rotation-interval: Secret Rotation Interval

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pltz5MhfXqmZV1kKsrebclGXnFu6KAauSPtsvBltxN-6-541m_g72V9fXexLsG4y09YQXpEnaj4HhbMj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：secret-rotation-interval
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the rotation interval for your AWS Secrets Manager secrets is configured to meet security and compliance requirements.

## PoC

```yaml
id: secret-rotation-interval

info:
  name: Secret Rotation Interval
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that the rotation interval for your AWS Secrets Manager secrets is configured to meet security and compliance requirements.
  impact: |
    Disabling secret rotation intervals increases the risk of long-term exposure to compromised credentials, making the system vulnerable to unauthorized access.
  remediation: |
    Enable automatic secret rotation in AWS by configuring AWS Secrets Manager with a defined rotation interval (e.g., every 30 days) and using Lambda functions to automate the rotation process, ensuring credentials are regularly updated and secure.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/SecretsManager/rotation-interval.html
    - https://docs.aws.amazon.com/cli/latest/reference/secretsmanager/rotate-secret.html
  tags: cloud,devops,aws,amazon,secret-manager,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let SecretListName of iterate(template.secrets)){
    set("secretlist", SecretListName)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws secretsmanager list-secrets --region $region --query 'SecretList[*].Name' --output json

    extractors:
      - type: json
        name: secrets
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
        aws secretsmanager describe-secret --region $region --secret-id $secretlist --query 'RotationRules.AutomaticallyAfterDays'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"Secret Rotation Interval  " + secretlist + " is not defined"'
# digest: 4a0a00473045022035d594b724eb24fcd529c9ded97979878730061ca3d889f92f720560f8e023b802210082500861e2cb751d3b7625b7376537c4de1aea0a8d6cc55f16e733d3849925c8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_secret-rotation-interval-secret-rotation-interval.yaml`](../../pocs/2025/2025_secret-rotation-interval-secret-rotation-interval.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/secrets-manager/secret-rotation-interval.yaml
- https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html
- https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_schedule.html
- https://oneuptime.com/blog/post/2026-02-09-secret-rotation-external-secrets-refresh/view
- https://zaccharles.medium.com/how-secrets-manager-schedules-automatic-rotations-e9f5f50de8aa
- https://www.groundcover.com/learn/security/secret-rotation-how-it-works-challenges-best-practices
- https://docs.doppler.com/docs/secrets-rotation
- https://github.com/Azure/secrets-store-csi-driver-provider-azure/issues/606
- https://www.oasis.security/glossary/secret-rotation
- https://cloud.ibm.com/docs/secrets-manager?topic=secrets-manager-best-practices-rotate-secrets
- https://www.akeyless.io/secrets-management-glossary/secret-rotation/
