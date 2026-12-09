---
title: 'gcloud-critical-service-apis-disabled: Critical Service APIs Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/api/gcloud-critical-service-apis-disabled.yaml
biupoc_url: https://poc.biu.life/ti/FllTVDpV0AGLGKwBB_kBBUuPOfaZekJv4srxpkAp7jxjj88_boAq6WBhZQ3QIXot6Qkw6ZgfcMm320NZWGzNt0s9bzITzxm8-Gw2W-j6sG3xYW8
references:
- https://docs.cloud.google.com/service-usage/docs/enable-disable
- https://oneuptime.com/blog/post/2026-01-24-gcp-api-not-enabled-errors/view
- https://stackoverflow.com/questions/72355573/google-cloud-service-api-enable-disable-error-gcloud-services-enable-permiss
- https://support.google.com/googleapi/answer/6158841?hl=en
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/security-command-center/docs/findings/threats/yl2-service-api-disabled
- https://cloudwebschool.com/docs/gcp/fundamentals/enabling-apis/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/allowed-apis-and-services.html
---

# gcloud-critical-service-apis-disabled: Critical Service APIs Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FllTVDpV0AGLGKwBB_kBBUuPOfaZekJv4srxpkAp7jxjj88_boAq6WBhZQ3QIXot6Qkw6ZgfcMm320NZWGzNt0s9bzITzxm8-Gw2W-j6sG3xYW8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that critical service APIs are enabled for your GCP projects to gain access to essential functionalities and services provided by Google Cloud Platform (GCP), manage your project resources efficiently, enhance the security of your cloud environment, and track your usage and billing. The critical service APIs include, but are not limited to, Identity and Access Management (IAM) API, Compute Engine API, Cloud Storage, Google Cloud Pub/Sub API, Cloud Key Management Service (KMS) API, and Cloud Logging API.

## PoC

```yaml
id: gcloud-critical-service-apis-disabled

info:
  name: Critical Service APIs Not Enabled
  author: princechaddha
  severity: critical
  description: |
    Ensure that critical service APIs are enabled for your GCP projects to gain access to essential functionalities and services provided by Google Cloud Platform (GCP), manage your project resources efficiently, enhance the security of your cloud environment, and track your usage and billing. The critical service APIs include, but are not limited to, Identity and Access Management (IAM) API, Compute Engine API, Cloud Storage, Google Cloud Pub/Sub API, Cloud Key Management Service (KMS) API, and Cloud Logging API.
  impact: |
    Disabling critical service APIs can prevent the proper management and security of GCP resources, potentially leading to service disruptions or compromised security.
  remediation: |
    Enable the necessary service APIs via the GCP Console or the gcloud command-line tool for each project where they are found to be disabled.
  reference:
    - https://cloud.google.com/service-usage/docs/enable-disable
  tags: cloud,devops,gcp,gcloud,api-management,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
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
      gcloud services list --project $projectId --enabled --filter=name:iam.googleapis.com --format="json" | jq '.'

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - '"Critical API not enabled: IAM API in Project: " + projectId'
# digest: 4a0a004730450221008a33e85deb35cb7e682c6875bd120be993c3a552deaa4cd2831b5531d9efe550022013a2421e83defe9ea15eb71ffe62daaabb0dca6395e27b06449c3c81f7a43abe:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-critical-service-apis-disabled-critical-service-apis-not-enabled.yaml`](../../pocs/2025/2025_gcloud-critical-service-apis-disabled-critical-service-apis-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/api/gcloud-critical-service-apis-disabled.yaml
- https://docs.cloud.google.com/service-usage/docs/enable-disable
- https://oneuptime.com/blog/post/2026-01-24-gcp-api-not-enabled-errors/view
- https://stackoverflow.com/questions/72355573/google-cloud-service-api-enable-disable-error-gcloud-services-enable-permiss
- https://support.google.com/googleapi/answer/6158841?hl=en
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/security-command-center/docs/findings/threats/yl2-service-api-disabled
- https://cloudwebschool.com/docs/gcp/fundamentals/enabling-apis/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/allowed-apis-and-services.html
