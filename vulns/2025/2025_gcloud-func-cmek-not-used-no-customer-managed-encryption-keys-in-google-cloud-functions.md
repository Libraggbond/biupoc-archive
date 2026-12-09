---
title: 'gcloud-func-cmek-not-used: No Customer-Managed Encryption Keys in Google Cloud Functions'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud func cmek
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-cmek-not-used.yaml
biupoc_url: https://poc.biu.life/ti/5uaLNKd6YeAc_Rcz3ZYnOhx7-v9PRD_FBXsSPH5qdNpIF93XoLkuspWDS7xFOROg85Xixt6uHNSLa5ffxO_sCgJQyzVjMc8NN0L8pH-riXL4Vfz8_pJwwoG1aSs87ZW-leKSYaLfxw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-cmek-not-used.yaml
- https://codelabs.developers.google.com/use-cmek-to-encrypt-cloud-functions
- https://cloud.google.com/functions/docs/securing/cmek
- https://docs.cloud.google.com/run/docs/securing/using-cmek
- https://cloud.google.com/kms/docs/cmek
---

# gcloud-func-cmek-not-used: No Customer-Managed Encryption Keys in Google Cloud Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5uaLNKd6YeAc_Rcz3ZYnOhx7-v9PRD_FBXsSPH5qdNpIF93XoLkuspWDS7xFOROg85Xixt6uHNSLa5ffxO_sCgJQyzVjMc8NN0L8pH-riXL4Vfz8_pJwwoG1aSs87ZW-leKSYaLfxw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud func cmek
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud functions use Customer-Managed Encryption Keys (CMEK) instead of Google-managed encryption keys to encrypt data at rest. CMEKs provide greater control over the encryption and decryption process, enabling you to meet stringent compliance requirements.

## PoC

```yaml
id: gcloud-func-cmek-not-used

info:
  name: No Customer-Managed Encryption Keys in Google Cloud Functions
  author: princechaddha
  severity: high
  description: |
    Ensure that your Google Cloud functions use Customer-Managed Encryption Keys (CMEK) instead of Google-managed encryption keys to encrypt data at rest. CMEKs provide greater control over the encryption and decryption process, enabling you to meet stringent compliance requirements.
  impact: |
    Using Google-managed encryption keys instead of CMEKs reduces your ability to control the encryption process and comply with certain regulatory standards.
  remediation: |
    Configure your Google Cloud functions to use Customer-Managed Encryption Keys (CMEK) to ensure data encryption at rest is managed according to your compliance and security requirements.
  reference:
    - https://cloud.google.com/functions/docs/securing/managing-encryption-keys
  tags: cloud,devops,gcp,gcloud,google-cloud-functions,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let functionName of iterate(template.functions)){
      set("functionName", functionName)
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
      gcloud functions list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: functions
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud functions describe $functionName --format="json(kmsKeyName)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Function not using CMEK: " + functionName + " in " + projectId + " project"'
# digest: 4a0a00473045022036beb2fd770344d590d37a8790e66f07d95b0f780fcca88dd87eb122dc5113f5022100ad2e88670bf9c93de176a2c68bc25d3c01a749aa3236f6736614fbf6b46de3a9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-func-cmek-not-used-no-customer-managed-encryption-keys-in-google-cloud-functions.yaml`](../../pocs/2025/2025_gcloud-func-cmek-not-used-no-customer-managed-encryption-keys-in-google-cloud-functions.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-cmek-not-used.yaml
- https://codelabs.developers.google.com/use-cmek-to-encrypt-cloud-functions
- https://cloud.google.com/functions/docs/securing/cmek
- https://docs.cloud.google.com/run/docs/securing/using-cmek
- https://cloud.google.com/kms/docs/cmek
