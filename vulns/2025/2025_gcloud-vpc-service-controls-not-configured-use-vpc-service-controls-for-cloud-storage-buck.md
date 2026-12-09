---
title: 'gcloud-vpc-service-controls-not-configured: Use VPC Service Controls for Cloud Storage Buckets'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-vpc-service-controls-not-configured
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-vpc-service-controls-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/hpCBShS-20aqyJthZfZsawotmujT_oO0Lc9--3IKGRCqnHlCqw7h0JyV0bypAfP4kh-LeRb_mSz4ZqY9otNlaVYPthRamfwbLRGgNUW8TSG4UOyr6IEKXSY6Fi38IooSS1pn-dyv-A
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudStorage/use-vpc-service-controls.html
- https://docs.cloud.google.com/vpc-service-controls/docs/troubleshoot-services-within-perimeter
- https://docs.cloud.google.com/vpc-service-controls/docs/troubleshooting
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-vpc-service-controls-for-google-cloud-storage/view
- https://cloud.google.com/security/vpc-service-controls
- https://cloud.google.com/blog/products/storage-data-transfer/using-vpc-service-controls-and-the-cloud-storage-transfer-service-to-move-data-from-s3-to-cloud-storage
- https://stackoverflow.com/questions/77611937/manage-access-to-gcs-buckets-using-vpc-service-controls
---

# gcloud-vpc-service-controls-not-configured: Use VPC Service Controls for Cloud Storage Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hpCBShS-20aqyJthZfZsawotmujT_oO0Lc9--3IKGRCqnHlCqw7h0JyV0bypAfP4kh-LeRb_mSz4ZqY9otNlaVYPthRamfwbLRGgNUW8TSG4UOyr6IEKXSY6Fi38IooSS1pn-dyv-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-vpc-service-controls-not-configured
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that VPC Service Controls are used to configure a security perimeter around your Google Cloud Storage buckets to prevent data exfiltration and enhance the security posture of your cloud environment.

## PoC

```yaml
id: gcloud-vpc-service-controls-not-configured

info:
  name: Use VPC Service Controls for Cloud Storage Buckets
  author: princechaddha
  severity: medium
  description: |
    Ensure that VPC Service Controls are used to configure a security perimeter around your Google Cloud Storage buckets to prevent data exfiltration and enhance the security posture of your cloud environment.
  impact: |
    Without VPC Service Controls, sensitive data in your Google Cloud Storage buckets is at a higher risk of unauthorized access and exfiltration.
  remediation: |
    Configure VPC Service Controls with a security perimeter that includes the Cloud Storage service (storage.googleapis.com) to protect your sensitive data.
  reference:
    - https://cloud.google.com/vpc-service-controls/docs/overview
  tags: cloud,devops,gcp,gcloud,google-cloud-storage,vpc-service-controls,security,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let perimeterName of iterate(template.perimeters)){
      set("perimeterName", perimeterName)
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
      gcloud access-context-manager perimeters list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: perimeters
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud access-context-manager perimeters describe $perimeterName --project $projectId --format=json | jq -r '.status.restrictedServices[]? // "null"'

    matchers:
      - type: word
        words:
          - 'storage.googleapis.com'

    extractors:
      - type: dsl
        dsl:
          - '"The VPC Service Perimeter " + perimeterName + " in project " + projectId + " does not include storage.googleapis.com, leaving Cloud Storage buckets unprotected."'
# digest: 4a0a00473045022100e0c749fa7ab8e6de075a46c7c41aa9d595a2bf0a68d1ad89f7d99659a1e37d480220163aa5c74cf3a4753b51fe9968e4aa61102a960789c49d80cf5f34bfa0e9a229:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vpc-service-controls-not-configured-use-vpc-service-controls-for-cloud-storage-buck.yaml`](../../pocs/2025/2025_gcloud-vpc-service-controls-not-configured-use-vpc-service-controls-for-cloud-storage-buck.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-vpc-service-controls-not-configured.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudStorage/use-vpc-service-controls.html
- https://docs.cloud.google.com/vpc-service-controls/docs/troubleshoot-services-within-perimeter
- https://docs.cloud.google.com/vpc-service-controls/docs/troubleshooting
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-vpc-service-controls-for-google-cloud-storage/view
- https://cloud.google.com/security/vpc-service-controls
- https://cloud.google.com/blog/products/storage-data-transfer/using-vpc-service-controls-and-the-cloud-storage-transfer-service-to-move-data-from-s3-to-cloud-storage
- https://stackoverflow.com/questions/77611937/manage-access-to-gcs-buckets-using-vpc-service-controls
