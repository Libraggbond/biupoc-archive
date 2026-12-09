---
title: 'gcloud-func-secrets-unmanaged: Use Secrets Manager for Managing Secrets in Google Cloud Functions'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-func-secrets-unmanaged
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-secrets-unmanaged.yaml
biupoc_url: https://poc.biu.life/ti/fSDovyv1KtJCMEyC5EJtJp7XydbwlAuJwjd-oU8ZhfYSy5jEiGnUHEyuYtNUfXGGTztLBXeUb2Osyc-ZuFnpUXYx5YefU6Si1-v1-QOoV93UyXDUdhUEoZQeTH35Y8LfznV1
references:
- https://cloud.google.com/blog/products/serverless/cloud-functions-integrates-with-google-secret-manager
- https://cloud.google.com/functions/docs/configuring/secrets
- https://stackoverflow.com/questions/47667422/how-do-i-handle-secrets-in-google-cloud-functions
- https://oneuptime.com/blog/post/2026-02-17-how-to-access-gcp-secret-manager-secrets-from-cloud-functions/view
- https://medium.com/google-cloud/managing-secrets-for-gcp-cloud-functions-844a56c8a820
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudFunction/functions-secrets-manager.html
- https://beranger.medium.com/native-implementation-of-google-secret-manager-in-cloud-functions-93a1732dd175
- https://oneuptime.com/blog/post/2026-02-17-how-to-use-secret-manager-with-cloud-functions-to-securely-access-api-keys-and-database-credentials/view
- https://www.binadox.com/blog/binadox-article-functions-secrets-manager/
---

# gcloud-func-secrets-unmanaged: Use Secrets Manager for Managing Secrets in Google Cloud Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fSDovyv1KtJCMEyC5EJtJp7XydbwlAuJwjd-oU8ZhfYSy5jEiGnUHEyuYtNUfXGGTztLBXeUb2Osyc-ZuFnpUXYx5YefU6Si1-v1-QOoV93UyXDUdhUEoZQeTH35Y8LfznV1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-func-secrets-unmanaged
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

To prevent unauthorized access or accidental exposure of sensitive information, ensure that Secrets Manager service is used to store and manage secrets instead of storing them in cleartext within Cloud Functions environment variables.

## PoC

```yaml
id: gcloud-func-secrets-unmanaged

info:
  name: Use Secrets Manager for Managing Secrets in Google Cloud Functions
  author: princechaddha
  severity: medium
  description: |
    To prevent unauthorized access or accidental exposure of sensitive information, ensure that Secrets Manager service is used to store and manage secrets instead of storing them in cleartext within Cloud Functions environment variables.
  impact: |
    Storing secrets in environment variables without encryption can expose sensitive information to unauthorized access, potentially leading to security breaches and compliance issues.
  remediation: |
    Refactor your Google Cloud Functions to use Secrets Manager for managing sensitive configuration settings instead of storing them directly in environment variables.
  reference:
    - https://cloud.google.com/functions/docs/securing/managing-secrets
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
      gcloud functions describe $functionName --format="json(serviceConfig.environmentVariables,buildConfig.environmentVariables)"

    matchers:
      - type: word
        words:
          - 'PASSWORD'
          - 'API_KEY'
          - 'SECRET_KEY'
          - 'ACCESS_TOKEN'
          - 'TOKEN'
        case-insensitive: true
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Sensitive information found in environment variables for function: " + functionName + ", Project: " + projectId'
# digest: 4a0a00473045022100e990f9b65300b3b54057775bf8ae1b94bd107ba5a3196832aa226ae9ddfee08d02202b6647b244be5159434a48b5d76dd66c833a6de473ab15128114639326f01dc9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-func-secrets-unmanaged-use-secrets-manager-for-managing-secrets-in-google-cloud-fun.yaml`](../../pocs/2025/2025_gcloud-func-secrets-unmanaged-use-secrets-manager-for-managing-secrets-in-google-cloud-fun.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-secrets-unmanaged.yaml
- https://cloud.google.com/blog/products/serverless/cloud-functions-integrates-with-google-secret-manager
- https://cloud.google.com/functions/docs/configuring/secrets
- https://stackoverflow.com/questions/47667422/how-do-i-handle-secrets-in-google-cloud-functions
- https://oneuptime.com/blog/post/2026-02-17-how-to-access-gcp-secret-manager-secrets-from-cloud-functions/view
- https://medium.com/google-cloud/managing-secrets-for-gcp-cloud-functions-844a56c8a820
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudFunction/functions-secrets-manager.html
- https://beranger.medium.com/native-implementation-of-google-secret-manager-in-cloud-functions-93a1732dd175
- https://oneuptime.com/blog/post/2026-02-17-how-to-use-secret-manager-with-cloud-functions-to-securely-access-api-keys-and-database-credentials/view
- https://www.binadox.com/blog/binadox-article-functions-secrets-manager/
