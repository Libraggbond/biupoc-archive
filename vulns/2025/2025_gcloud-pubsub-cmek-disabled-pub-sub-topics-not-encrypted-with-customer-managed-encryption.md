---
title: 'gcloud-pubsub-cmek-disabled: Pub/Sub Topics Not Encrypted with Customer-Managed Encryption Keys'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/pubsub/gcloud-pubsub-cmek-disabled.yaml
biupoc_url: https://poc.biu.life/ti/7m3g95inc_th4i7hPHGz-hjtRodirw7_VIKvh47TPGWRAx9k3JTlVF602uFwkwkZQOwV6GzeT9e7MrXCK-yPLV7QdQBJeXmDFylEAu68VcDVRqqIOiR-wdb9qUc1htebHR1Gs_Xqi9bcXgTXEFk
references:
- https://docs.cloud.google.com/pubsub/docs/encryption
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudPubSub/enable-encryption-with-cmks-for-pub-sub-topics.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/ensure-gcp-pubsub-topics-are-encrypted-with-customer-supplied-encryption-keys-csek
- https://stackoverflow.com/questions/69077641/how-to-create-pubsub-topic-with-customer-managed-encryption-key-in-java
- https://guides.spectralops.io/docs/d9_gcp_cry_06
- https://www.binadox.com/blog/binadox-article-enable-encryption-with-cmks-for-pub-sub-topics/
- https://price2meet.com/gcp/docs/pubsub_docs_cmek.pdf
---

# gcloud-pubsub-cmek-disabled: Pub/Sub Topics Not Encrypted with Customer-Managed Encryption Keys

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7m3g95inc_th4i7hPHGz-hjtRodirw7_VIKvh47TPGWRAx9k3JTlVF602uFwkwkZQOwV6GzeT9e7MrXCK-yPLV7QdQBJeXmDFylEAu68VcDVRqqIOiR-wdb9qUc1htebHR1Gs_Xqi9bcXgTXEFk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Pub/Sub topics are encrypted using Customer-Managed Encryption Keys (CMEKs) to have full control over the data encryption and decryption process. Customer-Managed Encryption Keys (CMEKs) allow you to create and manage your own encryption keys with Cloud Key Management Service (Cloud KMS).

## PoC

```yaml
id: gcloud-pubsub-cmek-disabled

info:
  name: Pub/Sub Topics Not Encrypted with Customer-Managed Encryption Keys
  author: princechaddha
  severity: high
  description: |
    Ensure that your Google Cloud Pub/Sub topics are encrypted using Customer-Managed Encryption Keys (CMEKs) to have full control over the data encryption and decryption process. Customer-Managed Encryption Keys (CMEKs) allow you to create and manage your own encryption keys with Cloud Key Management Service (Cloud KMS).
  impact: |
    Not using CMEKs for Pub/Sub topics can result in less control over data encryption and potential exposure to unauthorized access.
  remediation: |
    Configure your Pub/Sub topics to use Customer-Managed Encryption Keys (CMEKs) by specifying a Cloud KMS key during the topic creation or update process.
  reference:
    - https://cloud.google.com/pubsub/docs/encryption
  tags: cloud,devops,gcp,gcloud,google-cloud-pubsub,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let pubsubTopic of iterate(template.topics)){
      set("pubsubTopic", pubsubTopic)
      code(3)
    }
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud projects list --format="json(projectId)"

    extractors:
      - type: json
        name: projectIds
        internal: true
        json:
          - '.[].projectId'

  - engine:
      - sh
      - bash
    source: |
      gcloud pubsub topics list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: topics
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud pubsub topics describe $pubsubTopic --format="json(kmsKeyName)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Pub/Sub Topic " + pubsubTopic + " in project " + projectId + " is not encrypted with Customer-Managed Encryption Key (CMEK)"'
# digest: 4b0a00483046022100f2496beaf38e13932578c6da9f3f3374d0276e060879452a8b3c3a8ca2ef7821022100de6502bce0556b10d1d677c2aec29432b4793b79853ad0dd18ac4c682f7dc9c9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pubsub-cmek-disabled-pub-sub-topics-not-encrypted-with-customer-managed-encryption.yaml`](../../pocs/2025/2025_gcloud-pubsub-cmek-disabled-pub-sub-topics-not-encrypted-with-customer-managed-encryption.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/pubsub/gcloud-pubsub-cmek-disabled.yaml
- https://docs.cloud.google.com/pubsub/docs/encryption
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudPubSub/enable-encryption-with-cmks-for-pub-sub-topics.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/ensure-gcp-pubsub-topics-are-encrypted-with-customer-supplied-encryption-keys-csek
- https://stackoverflow.com/questions/69077641/how-to-create-pubsub-topic-with-customer-managed-encryption-key-in-java
- https://guides.spectralops.io/docs/d9_gcp_cry_06
- https://www.binadox.com/blog/binadox-article-enable-encryption-with-cmks-for-pub-sub-topics/
- https://price2meet.com/gcp/docs/pubsub_docs_cmek.pdf
