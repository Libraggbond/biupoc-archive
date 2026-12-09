---
title: 'gcloud-api-key-restrictions-missing: Missing API Key API Restrictions'
cve: ''
severity: 中危
type: ''
vendor: ''
product: GCLOUD API Key Restrictions Missing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/api/gcloud-api-key-restrictions-missing.yaml
biupoc_url: https://poc.biu.life/ti/dPu-Mm3VSecdlS_ryBv8_yNIwMG6w6Vlp6Qa4PAtNGfvaYrAtA7el6fIFTveXqdsgK5UNRNkVjnFEbeDxoACMkdg-gwpRcevJskDIA
references:
- https://stackoverflow.com/questions/47520365/gcloud-api-key-api-restriction-tab-disappeared
- https://docs.cloud.google.com/api-keys/docs/add-restrictions-api-keys
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudAPI/check-for-api-key-api-restrictions.html
- https://docs.cloud.google.com/docs/authentication/api-keys
- https://developers.google.com/maps/api-security-best-practices
- https://issuetracker.google.com/issues/69715011
- https://www.binadox.com/blog/binadox-article-check-for-api-key-application-restrictions/
- https://mapsplatform.google.com/resources/blog/google-maps-platform-best-practices-restricting-api-keys/
- https://discuss.google.dev/t/api-key-restrictions-bug-i-cant-set-my-key-restriction-to-none/359105
- https://nuclei-templates.com/vulnerability/dast/
---

# gcloud-api-key-restrictions-missing: Missing API Key API Restrictions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dPu-Mm3VSecdlS_ryBv8_yNIwMG6w6Vlp6Qa4PAtNGfvaYrAtA7el6fIFTveXqdsgK5UNRNkVjnFEbeDxoACMkdg-gwpRcevJskDIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：GCLOUD API Key Restrictions Missing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the usage of your Google Cloud API keys is restricted to specific APIs such as Cloud Key Management Service (KMS) API, Cloud Storage API, Cloud Monitoring API, and Cloud Logging API. All Google Cloud API keys that are being used for production applications should use API restrictions.

## PoC

```yaml
id: gcloud-api-key-restrictions-missing

info:
  name: Missing API Key API Restrictions
  author: princechaddha
  severity: medium
  description: |
    Ensure that the usage of your Google Cloud API keys is restricted to specific APIs such as Cloud Key Management Service (KMS) API, Cloud Storage API, Cloud Monitoring API, and Cloud Logging API. All Google Cloud API keys that are being used for production applications should use API restrictions.
  impact: |
    API keys without specific API restrictions can be used to access any GCP API, potentially leading to unauthorized access and misuse of resources. Implementing API restrictions helps in limiting the scope of API keys to intended services only.
  remediation: |
    Apply API restrictions to each Google Cloud API key to limit their usage to specific APIs. This can be managed through the Google Cloud Console or using the gcloud command-line tool.
  reference:
    - https://cloud.google.com/api-keys/docs/restricting-api-keys
  tags: cloud,devops,gcp,gcloud,api-keys,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let apiKey of iterate(template.apiKeys)){
      set("apiKeyUid", apiKey)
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
      gcloud alpha services api-keys list --project=$projectId --format="json(uid)"

    extractors:
      - type: json
        name: apiKeys
        internal: true
        json:
          - '.[].uid'

  - engine:
      - sh
      - bash
    source: |
      gcloud alpha services api-keys describe $apiKeyUid --format="json(restrictions)"

    matchers:
      - type: word
        part: body
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Unrestricted API Key: " + apiKeyUid + " in Project: " + projectId'
# digest: 4b0a00483046022100b6b2f16aaed30fbe7cf6f76b17cd99ebb5394c3f78c791dd66de6d10bdbab3ab022100858dcb4e5f0139b7c9e1431d7318a4ddf89998fb7cc475285f14c0c5fb3819a0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-api-key-restrictions-missing-missing-api-key-api-restrictions.yaml`](../../pocs/2025/2025_gcloud-api-key-restrictions-missing-missing-api-key-api-restrictions.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/api/gcloud-api-key-restrictions-missing.yaml
- https://stackoverflow.com/questions/47520365/gcloud-api-key-api-restriction-tab-disappeared
- https://docs.cloud.google.com/api-keys/docs/add-restrictions-api-keys
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudAPI/check-for-api-key-api-restrictions.html
- https://docs.cloud.google.com/docs/authentication/api-keys
- https://developers.google.com/maps/api-security-best-practices
- https://issuetracker.google.com/issues/69715011
- https://www.binadox.com/blog/binadox-article-check-for-api-key-application-restrictions/
- https://mapsplatform.google.com/resources/blog/google-maps-platform-best-practices-restricting-api-keys/
- https://discuss.google.dev/t/api-key-restrictions-bug-i-cant-set-my-key-restriction-to-none/359105
- https://nuclei-templates.com/vulnerability/dast/
