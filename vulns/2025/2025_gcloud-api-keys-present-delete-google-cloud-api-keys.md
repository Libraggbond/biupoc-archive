---
title: 'gcloud-api-keys-present: Delete Google Cloud API Keys'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcloud-api-keys-present
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-api-keys-present.yaml
biupoc_url: https://poc.biu.life/ti/PWwatBjKv5nVVx3PgmS_rgkpTgcvS0Z-VW2Qzorq5EkCreyQRr3Yv7I6E_SEdQ2_H5UJf2qrYeICiH0KzXsFFB8lm5xnhp5FEKA
references:
- https://cve.imfht.com/poc_detail/7ca4a71c14f0c914a60209b67b5322626a542bc9
- https://docs.cloud.google.com/sdk/gcloud/reference/alpha/services/api-keys/delete
- https://docs.cloud.google.com/api-keys/docs/reference/rest/v2/projects.locations.keys/delete
- https://docs.cloud.google.com/docs/authentication/api-keys
- https://docs.cloud.google.com/api-keys/docs/create-manage-api-keys
- https://www.youtube.com/watch?v=n18F6Q6ntVo
- https://gist.github.com/jph00/3d12ac8ac76c7e7b3ef62dc889284838
---

# gcloud-api-keys-present: Delete Google Cloud API Keys

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PWwatBjKv5nVVx3PgmS_rgkpTgcvS0Z-VW2Qzorq5EkCreyQRr3Yv7I6E_SEdQ2_H5UJf2qrYeICiH0KzXsFFB8lm5xnhp5FEKA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcloud-api-keys-present
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all your Google Cloud projects are using standard authentication flow instead of API keys for authentication. Google Cloud Platform (GCP) API keys are simple encrypted strings that can be used when calling certain APIs which don't need to access private user data. GCP API keys are usually accessible to clients, as they can be publicly viewed from within a browser, making it easy to discover and steal an API key.

## PoC

```yaml
id: gcloud-api-keys-present

info:
  name: Delete Google Cloud API Keys
  author: princechaddha
  severity: low
  description: |
    Ensure that all your Google Cloud projects are using standard authentication flow instead of API keys for authentication. Google Cloud Platform (GCP) API keys are simple encrypted strings that can be used when calling certain APIs which don't need to access private user data. GCP API keys are usually accessible to clients, as they can be publicly viewed from within a browser, making it easy to discover and steal an API key.
  impact: |
    Using API keys that are publicly accessible can lead to unauthorized access and potential security breaches.
  remediation: |
    Remove all API keys and replace them with standard authentication methods to secure your applications.
  reference:
    - https://cloud.google.com/docs/authentication/api-keys
  tags: cloud,devops,gcp,gcloud,google-cloud-api,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let apiKey of iterate(template.apiKeys)){
      javascript(1)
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
      gcloud alpha services api-keys list --project=$projectId --format="json(keyId)"
    extractors:
      - type: json
        name: apiKeys
        internal: true
        json:
          - '.[].keyId'

javascript:
  - code: |
      let apiKey = template.apiKey;
      let projectId = template.projectId;
      if (apiKey) {
        Export("API key " + apiKey + " found in Project " + projectId);
      }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a0046304402206810feba886ae7701bf4868be1fd8cca8c47317a75ddfa752b8a70fc02f36271022052ae9669645bccbd9d98e6bf6d11820ffcc29a3182fa0506a2a2a91b93ded722:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-api-keys-present-delete-google-cloud-api-keys.yaml`](../../pocs/2025/2025_gcloud-api-keys-present-delete-google-cloud-api-keys.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-api-keys-present.yaml
- https://cve.imfht.com/poc_detail/7ca4a71c14f0c914a60209b67b5322626a542bc9
- https://docs.cloud.google.com/sdk/gcloud/reference/alpha/services/api-keys/delete
- https://docs.cloud.google.com/api-keys/docs/reference/rest/v2/projects.locations.keys/delete
- https://docs.cloud.google.com/docs/authentication/api-keys
- https://docs.cloud.google.com/api-keys/docs/create-manage-api-keys
- https://www.youtube.com/watch?v=n18F6Q6ntVo
- https://gist.github.com/jph00/3d12ac8ac76c7e7b3ef62dc889284838
