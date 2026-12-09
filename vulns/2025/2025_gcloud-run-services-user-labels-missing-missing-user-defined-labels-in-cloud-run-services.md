---
title: 'gcloud-run-services-user-labels-missing: Missing User-Defined Labels in Cloud Run Services'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcloud run services user labels missing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/run/gcloud-run-services-user-labels-missing.yaml
biupoc_url: https://poc.biu.life/ti/dDsQVUCQOJYzUA9HzwZgvAHVDAaOLGDYiW7qfGxVYuvI-y-S1_L9jM3VWOP5XuvDwIlm0N1hF6dtoEGFN8ZGLFSbEzj4hxO0Q5foYub8o2x42c42xnrSSukXvHeC_u2r
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/run/gcloud-run-services-user-labels-missing.yaml
- https://cve.imfht.com/poc_detail/b0f966309db38f6a9c06567cfe9b358eb286cf25
- https://docs.cloud.google.com/run/docs/configuring/services/labels
- https://github.com/firebase/firebase-tools/issues/7850
- https://til.simonwillison.net/cloudrun/use-labels-for-billing-breakdown
---

# gcloud-run-services-user-labels-missing: Missing User-Defined Labels in Cloud Run Services

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dDsQVUCQOJYzUA9HzwZgvAHVDAaOLGDYiW7qfGxVYuvI-y-S1_L9jM3VWOP5XuvDwIlm0N1hF6dtoEGFN8ZGLFSbEzj4hxO0Q5foYub8o2x42c42xnrSSukXvHeC_u2r) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcloud run services user labels missing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that user-defined labels are being used to tag, collect, and organize Cloud Run services within your Google Cloud Platform (GCP) projects. User-defined labels are a lightweight and efficient way to group together related or associated cloud resources.

## PoC

```yaml
id: gcloud-run-services-user-labels-missing

info:
  name: Missing User-Defined Labels in Cloud Run Services
  author: princechaddha
  severity: low
  description: |
    Ensure that user-defined labels are being used to tag, collect, and organize Cloud Run services within your Google Cloud Platform (GCP) projects. User-defined labels are a lightweight and efficient way to group together related or associated cloud resources.
  impact: |
    Not using user-defined labels for Cloud Run services can lead to difficulties in managing, organizing, and categorizing resources, especially in large-scale environments.
  remediation: |
    Add user-defined labels to Cloud Run services to improve resource management. Ensure that the labels are meaningful and adhere to organizational standards for resource grouping.
  reference:
    - https://cloud.google.com/run/docs/configuring/labels
  tags: cloud,devops,gcp,gcloud,google-cloud-run,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let serviceDetail of iterate(template.services)){
      set("serviceName", serviceDetail.metadata.name)
      set("serviceLocation", serviceDetail.metadata.labels['cloud.googleapis.com/location'])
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
      gcloud run services list --project $projectId --format="json(metadata.name, metadata.labels)"

    extractors:
      - type: json
        name: services
        internal: true
        json:
          - '.[].metadata'

  - engine:
      - sh
      - bash
    source: |
      gcloud run services describe $serviceName --region=$serviceLocation --format="json(metadata.labels)"

    matchers:
      - type: word
        words:
          - 'cloud.googleapis.com'

    extractors:
      - type: dsl
        dsl:
          - '"Service " + serviceName + " in Location " + serviceLocation + " of Project " + projectId + " does not have user-defined labels for resource management."'
# digest: 4a0a00473045022100a75738e495aaa16fc27a639e4ab16b113266f9accb386bf728f3519008bf77d602200fc03a26ffbae36715854ef59005303007a78aa9ef3335954df476d356757c17:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-run-services-user-labels-missing-missing-user-defined-labels-in-cloud-run-services.yaml`](../../pocs/2025/2025_gcloud-run-services-user-labels-missing-missing-user-defined-labels-in-cloud-run-services.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/run/gcloud-run-services-user-labels-missing.yaml
- https://cve.imfht.com/poc_detail/b0f966309db38f6a9c06567cfe9b358eb286cf25
- https://docs.cloud.google.com/run/docs/configuring/services/labels
- https://github.com/firebase/firebase-tools/issues/7850
- https://til.simonwillison.net/cloudrun/use-labels-for-billing-breakdown
