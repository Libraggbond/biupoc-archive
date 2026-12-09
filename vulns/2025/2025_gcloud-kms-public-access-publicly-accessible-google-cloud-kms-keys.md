---
title: 'gcloud-kms-public-access: Publicly Accessible Google Cloud KMS Keys'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud-kms-public-access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/kms/gcloud-kms-public-access.yaml
biupoc_url: https://poc.biu.life/ti/1-stAYD-eqKQtRhcbv72x8YPnxTESbQVRkz-v_oMKZhqC8GwJeg13dO7GRPump5HiwQwrzWxVEO6-L_Wm8iYTbSqL1r6CvAlfI0MOcQcSzlK
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudKMS/publicly-accessible-kms-cryptokeys.html
- https://cloud-kb.sentinelone.com/migration/key-publicly-accessible
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-iam-policies/ensure-gcp-cloud-kms-key-rings-is-not-publicly-accessible-1
- https://orca.security/resources/blog/kms-key-is-anonymously-publicly-accessible/
- https://hub.prowler.com/check/kms_key_not_publicly_accessible
- https://support.icompaas.com/support/solutions/articles/62000232904-1-9-ensure-cloud-kms-cryptokeys-are-not-accessible-to-anonymous-or-public-users-automated-
- https://nuclei-templates.com/vulnerability/dast/
---

# gcloud-kms-public-access: Publicly Accessible Google Cloud KMS Keys

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1-stAYD-eqKQtRhcbv72x8YPnxTESbQVRkz-v_oMKZhqC8GwJeg13dO7GRPump5HiwQwrzWxVEO6-L_Wm8iYTbSqL1r6CvAlfI0MOcQcSzlK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-kms-public-access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the IAM policy associated with your Google Cloud Key Management Service (KMS) keys restricts anonymous and/or public access. The KMS cryptographic keys are controlled by Cloud IAM policies, which should not include bindings for "allUsers" and "allAuthenticatedUsers" to prevent public internet access.

## PoC

```yaml
id: gcloud-kms-public-access

info:
  name: Publicly Accessible Google Cloud KMS Keys
  author: princechaddha
  severity: high
  description: |
    Ensure that the IAM policy associated with your Google Cloud Key Management Service (KMS) keys restricts anonymous and/or public access. The KMS cryptographic keys are controlled by Cloud IAM policies, which should not include bindings for "allUsers" and "allAuthenticatedUsers" to prevent public internet access.
  impact: |
    If a KMS key is accessible to "allUsers" or "allAuthenticatedUsers", it means any internet user can access this cryptographic resource, potentially leading to unauthorized data access or manipulation.
  remediation: |
    Update the IAM policy for your KMS keys by removing any bindings that include "allUsers" or "allAuthenticatedUsers" to restrict access to authenticated and authorized users only.
  reference:
    - https://cloud.google.com/kms/docs/restricting-access
  tags: cloud,devops,gcp,gcloud,google-kms,gcp-cloud-config

flow: |
  code(1)
  for(let keyRing of iterate(template.keyRings)){
    set("keyRing", keyRing)
    code(2)
    for(let key of iterate(template.keys)){
      set("keyName", key)
      code(3)
    }
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud kms keyrings list --location=global --format="json(name)"

    extractors:
      - type: json
        name: keyRings
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud kms keys list --keyring=$keyRing --location=global --format="json(name)"

    extractors:
      - type: json
        name: keys
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud kms keys get-iam-policy $keyName --keyring=$keyRing --location=global --format="json"

    matchers:
      - type: word
        words:
          - "allUsers"
          - "allAuthenticatedUsers"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Public Access found in KMS Key: " + keyName + ", KeyRing: " + keyRing + ", Location: Global"'
# digest: 4a0a0047304502200402be881c65a286a9279a473cd5998ed03b59d7bc7b293fbcc7f066d97086a2022100890f44b29b1aa33d0c86d0403639c36d6da4fb6aa427a2fe9f26af3e6f42ef34:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-kms-public-access-publicly-accessible-google-cloud-kms-keys.yaml`](../../pocs/2025/2025_gcloud-kms-public-access-publicly-accessible-google-cloud-kms-keys.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/kms/gcloud-kms-public-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudKMS/publicly-accessible-kms-cryptokeys.html
- https://cloud-kb.sentinelone.com/migration/key-publicly-accessible
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-iam-policies/ensure-gcp-cloud-kms-key-rings-is-not-publicly-accessible-1
- https://orca.security/resources/blog/kms-key-is-anonymously-publicly-accessible/
- https://hub.prowler.com/check/kms_key_not_publicly_accessible
- https://support.icompaas.com/support/solutions/articles/62000232904-1-9-ensure-cloud-kms-cryptokeys-are-not-accessible-to-anonymous-or-public-users-automated-
- https://nuclei-templates.com/vulnerability/dast/
