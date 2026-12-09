---
title: 'secrets-rotation-disabled: Secret Rotation Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: secrets-rotation-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/secrets-manager/secrets-rotation-disabled.yaml
biupoc_url: https://poc.biu.life/ti/JSC_dwniDCl_7_GossyxL3hXu6ufWMQ-dmxhuqMXZxTp22bCx8BzDIYV7d8Ykr0a1IZruxnEhJv5qxqjbA
references:
- https://orca.security/resources/blog/aws-secrets-manager-secret-with-automatic-rotation-disabled/
- https://docs.aws.amazon.com/secretsmanager/latest/userguide/cancel-automatic-rotation.html
- https://stackoverflow.com/questions/64894547/how-to-disable-automatic-secret-rotation-of-aws-secrets-manager-using-terraform
- https://github.com/hashicorp/terraform-provider-aws/issues/38433
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/SecretsManager/rotation-enabled.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-2-57
---

# secrets-rotation-disabled: Secret Rotation Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JSC_dwniDCl_7_GossyxL3hXu6ufWMQ-dmxhuqMXZxTp22bCx8BzDIYV7d8Ykr0a1IZruxnEhJv5qxqjbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：secrets-rotation-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that AWS Secrets Manager service is configured to automatically rotate your service or database secrets (i.e. enable automatic rotation feature for your secrets).

## PoC

```yaml
id: secrets-rotation-disabled

info:
  name: Secret Rotation Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that AWS Secrets Manager service is configured to automatically rotate your service or database secrets (i.e. enable automatic rotation feature for your secrets).
  impact: |
    Secret rotation disabled in AWS increases the risk of credential compromise and prolonged unauthorized access due to outdated or exposed secrets.
  remediation: |
    Enable automatic secret rotation in AWS Secrets Manager by configuring a rotation schedule and associating a Lambda function to periodically update and securely rotate the secrets.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/SecretsManager/rotation-enabled.html
    - https://docs.aws.amazon.com/cli/latest/reference/secretsmanager/rotate-secret.html
  tags: cloud,devops,aws,amazon,secrets-manager,aws-cloud-config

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
        aws secretsmanager describe-secret --region $region --secret-id $secretlist --query 'RotationEnabled'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"Secrets Rotation  " + secretlist + " is disabled"'
# digest: 4a0a0047304502210091fb35bdf580e7dbd598d4cb8e8bc9de92998ab1a3030383f2d9bbb9efa7ef2c022028654469d379fa555d4e2240db82575a5372d4c7504e03e12709889a655876ab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_secrets-rotation-disabled-secret-rotation-disabled.yaml`](../../pocs/2025/2025_secrets-rotation-disabled-secret-rotation-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/secrets-manager/secrets-rotation-disabled.yaml
- https://orca.security/resources/blog/aws-secrets-manager-secret-with-automatic-rotation-disabled/
- https://docs.aws.amazon.com/secretsmanager/latest/userguide/cancel-automatic-rotation.html
- https://stackoverflow.com/questions/64894547/how-to-disable-automatic-secret-rotation-of-aws-secrets-manager-using-terraform
- https://github.com/hashicorp/terraform-provider-aws/issues/38433
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/SecretsManager/rotation-enabled.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-2-57
