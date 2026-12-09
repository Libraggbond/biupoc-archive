---
title: 'gcloud-filestore-no-cmek: Filestore Instance Not Using Customer-Managed Encryption Keys'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud-filestore
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/filestore/gcloud-filestore-no-cmek.yaml
biupoc_url: https://poc.biu.life/ti/cQc9xXIskQ3wTNs4dWXn3HYwGmUn2aaY36WMY9QBSaWdrVJtyemCWDMo4ody3qFY02IbwnAWpFriwM48Ti-nieayzJ2W1UF7kw-Bta_XCEqhm1Uxdl56S4FAmfJP2Mm7eucIb_Z6
references:
- https://docs.cloud.google.com/filestore/docs/cmek
- https://orca.security/resources/blog/filestore-not-encrypted-using-customer-managed-encryption-keys-cmek/
- https://www.binadox.com/blog/binadox-article-instances-encrypted-with-cmeks/
- https://docs.cloud.google.com/filestore/docs/cmek-organization-policy
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/Filestore/
- https://docs.cloud.google.com/filestore/docs/known-issues
- https://cloud.google.com/filestore
---

# gcloud-filestore-no-cmek: Filestore Instance Not Using Customer-Managed Encryption Keys

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cQc9xXIskQ3wTNs4dWXn3HYwGmUn2aaY36WMY9QBSaWdrVJtyemCWDMo4ody3qFY02IbwnAWpFriwM48Ti-nieayzJ2W1UF7kw-Bta_XCEqhm1Uxdl56S4FAmfJP2Mm7eucIb_Z6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-filestore
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that data stored on your Google Cloud Filestore instances is encrypted at rest with Customer-Managed Encryption Keys (CMEK) instead of Google-managed encryption keys. CMEKs provide greater control over the encryption and decryption process, enabling you to meet stringent compliance requirements.

## PoC

```yaml
id: gcloud-filestore-no-cmek

info:
  name: Filestore Instance Not Using Customer-Managed Encryption Keys
  author: princechaddha
  severity: high
  description: |
    Ensure that data stored on your Google Cloud Filestore instances is encrypted at rest with Customer-Managed Encryption Keys (CMEK) instead of Google-managed encryption keys. CMEKs provide greater control over the encryption and decryption process, enabling you to meet stringent compliance requirements.
  impact: |
    Without Customer-Managed Encryption Keys, you have less control over data encryption and key management, potentially impacting compliance requirements and security controls.
  remediation: |
    Re-create your Filestore instances with Customer-Managed Encryption Keys using Cloud KMS. Configure a key ring and CMK in Cloud KMS, then specify the key when creating the instance using the '--kms-key' flag or through the console.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/Filestore/instances-encrypted-with-cmeks.html
    - https://cloud.google.com/filestore/docs/encryption
  tags: cloud,devops,gcp,gcloud,filestore,security,encryption,cmek,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let instance of iterate(template.instances)){
      instance = JSON.parse(instance)
      set("instanceName", instance.name)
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
      gcloud filestore instances list --project $projectId --format="json"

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
      gcloud filestore instances describe $instanceName --format="json(kmsKeyName)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Filestore instance " + instanceName + " in project " + projectId + " is not encrypted with Customer-Managed Keys"'
# digest: 4b0a00483046022100fd2570405f1c980b4b00e67f6196382afe7256a57a48e0e84d7cfe692829cb69022100818fb544dedb23d518adf3957d5f3204d55a58873afd58e13283777684a714e8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-filestore-no-cmek-filestore-instance-not-using-customer-managed-encryption-keys.yaml`](../../pocs/2025/2025_gcloud-filestore-no-cmek-filestore-instance-not-using-customer-managed-encryption-keys.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/filestore/gcloud-filestore-no-cmek.yaml
- https://docs.cloud.google.com/filestore/docs/cmek
- https://orca.security/resources/blog/filestore-not-encrypted-using-customer-managed-encryption-keys-cmek/
- https://www.binadox.com/blog/binadox-article-instances-encrypted-with-cmeks/
- https://docs.cloud.google.com/filestore/docs/cmek-organization-policy
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/Filestore/
- https://docs.cloud.google.com/filestore/docs/known-issues
- https://cloud.google.com/filestore
