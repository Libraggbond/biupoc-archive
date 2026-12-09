---
title: 'gcloud-func-inactive-svc-acc: Inactive Service Accounts in Google Cloud Functions'
cve: ''
severity: 高危
type: ''
vendor: ''
product: g cloud func inactive svc acc
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-inactive-svc-acc.yaml
biupoc_url: https://poc.biu.life/ti/jdpP-4PLwgo4ujVnsbnhN1BKo1jKRDsQiVobh1SHt5hwm-kegXcD2WnsvhgcyKg6NHpW6T8zru1svz1E6sc-96O2UoYNWUngRy9wskj3ycFijVXqtQiDtjE65Sc_ahV6
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudFunction/inactive-or-missing-service-account.html
- https://docs.cloud.google.com/policy-intelligence/docs/service-account-insights
- https://docs.cloud.google.com/iam/docs/service-accounts-disable-enable
- https://ayushiagarwal1908.medium.com/hunting-unused-unactive-service-accounts-in-gcp-practical-approaches-for-iam-security-ac1d3423ee38
- https://www.binadox.com/blog/binadox-article-inactive-or-missing-service-account/
- https://docs.cloud.google.com/iam/docs/service-account-overview
- https://github.com/Cyclenerd/google-cloud-unused-service-accounts
---

# gcloud-func-inactive-svc-acc: Inactive Service Accounts in Google Cloud Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jdpP-4PLwgo4ujVnsbnhN1BKo1jKRDsQiVobh1SHt5hwm-kegXcD2WnsvhgcyKg6NHpW6T8zru1svz1E6sc-96O2UoYNWUngRy9wskj3ycFijVXqtQiDtjE65Sc_ahV6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：g cloud func inactive svc acc
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud functions are referencing existing, active service accounts in order to prevent execution failures and operational disruptions.

## PoC

```yaml
id: gcloud-func-inactive-svc-acc

info:
  name: Inactive Service Accounts in Google Cloud Functions
  author: princechaddha
  severity: high
  description: |
    Ensure that your Google Cloud functions are referencing existing, active service accounts in order to prevent execution failures and operational disruptions.
  impact: |
    Using inactive or deleted service accounts in Google Cloud Functions can lead to runtime errors and potential service disruption, affecting the stability and reliability of cloud services.
  remediation: |
    Verify and update the service accounts associated with your Google Cloud functions to ensure they are active and have the necessary permissions for function execution.
  reference:
    - https://cloud.google.com/functions/docs/securing/managing-access-iam
  tags: cloud,devops,gcp,gcloud,google-cloud-functions,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let functionName of iterate(template.functions)){
      set("functionName", functionName)
      code(3)
        for(let serviceAccountEmail of iterate(template.serviceAccountEmail)){
        set("serviceAccountEmail", serviceAccountEmail)
        code(4)
      }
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
      gcloud functions describe $functionName --format="json(serviceConfig.serviceAccountEmail)"

    extractors:
      - type: json
        name: serviceAccountEmail
        internal: true
        json:
          - '.[].serviceAccountEmail'

  - engine:
      - sh
      - bash
    source: |
      gcloud iam service-accounts describe $serviceAccountEmail --format="json(disabled)"

    matchers:
      - type: word
        words:
          - 'PERMISSION_DENIED:'
          - 'ERROR:'
          - 'disabled'
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Inactive Service Account: " + serviceAccountEmail + ", Function: " + functionName + " in " + projectId + " project"'
# digest: 4b0a00483046022100b3a88d907cebddde0a630870a7c5ca519f91bcc44458251a401c29d179f8d1a7022100a890c368897f632fea8e9340f73adde68fe56e87c3f8b55fdd7d8d5aa7a3d73d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-func-inactive-svc-acc-inactive-service-accounts-in-google-cloud-functions.yaml`](../../pocs/2025/2025_gcloud-func-inactive-svc-acc-inactive-service-accounts-in-google-cloud-functions.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-inactive-svc-acc.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudFunction/inactive-or-missing-service-account.html
- https://docs.cloud.google.com/policy-intelligence/docs/service-account-insights
- https://docs.cloud.google.com/iam/docs/service-accounts-disable-enable
- https://ayushiagarwal1908.medium.com/hunting-unused-unactive-service-accounts-in-gcp-practical-approaches-for-iam-security-ac1d3423ee38
- https://www.binadox.com/blog/binadox-article-inactive-or-missing-service-account/
- https://docs.cloud.google.com/iam/docs/service-account-overview
- https://github.com/Cyclenerd/google-cloud-unused-service-accounts
