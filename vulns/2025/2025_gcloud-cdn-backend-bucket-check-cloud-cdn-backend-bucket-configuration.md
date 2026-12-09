---
title: 'gcloud-cdn-backend-bucket: Check Cloud CDN Backend Bucket Configuration'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-cdn-backend-bucket
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/cdn/gcloud-cdn-backend-bucket.yaml
biupoc_url: https://poc.biu.life/ti/xdJ3tbj0hqxlfqV7TVlFvcoKnx0Mf9eRXhBMStlFb78YCHgQCfi9T1rihEsMNLSQV4e0JMzP43tyxhGSrexk-sXZ5WR_rdiszcuQjybZHgy88lkK
references:
- https://docs.cloud.google.com/cdn/docs/setting-up-cdn-with-bucket
- https://docs.cloud.google.com/cdn/docs/quickstart-backend-bucket-console
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-backend-buckets-with-cloud-storage-behind-a-gcp-load-balancer/view
- https://www.reddit.com/r/googlecloud/comments/1hjfss5/setting_up_cloud_cdn/
- https://docs.cloud.google.com/load-balancing/docs/backend-bucket
- https://cloudanix.com/docs/gcp/audit/gcpcdnmonitoring/rules/cdn_backend_buckets_cdn_enabled_remediation
- https://nuclei-templates.com/vulnerability/dast/
- https://www.pulumi.com/registry/packages/gcp/api-docs/compute/backendbucket/
- https://docs.chef.io/inspec/resource_packs/gcp/google_compute_backend_bucket/
---

# gcloud-cdn-backend-bucket: Check Cloud CDN Backend Bucket Configuration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xdJ3tbj0hqxlfqV7TVlFvcoKnx0Mf9eRXhBMStlFb78YCHgQCfi9T1rihEsMNLSQV4e0JMzP43tyxhGSrexk-sXZ5WR_rdiszcuQjybZHgy88lkK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-cdn-backend-bucket
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Cloud CDN origin associated with your Google Cloud load balancer points to a backend bucket instead of a backend service in order to provide enhanced performance, cost savings, simplified management, and the ability to customize caching rules.

## PoC

```yaml
id: gcloud-cdn-backend-bucket

info:
  name: Check Cloud CDN Backend Bucket Configuration
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Cloud CDN origin associated with your Google Cloud load balancer points to a backend bucket instead of a backend service in order to provide enhanced performance, cost savings, simplified management, and the ability to customize caching rules.
  impact: |
    Using a backend service as the Cloud CDN origin instead of a backend bucket may lead to increased costs, complex management, and suboptimal caching configurations, impacting performance and operational efficiency.
  remediation: |
    Reconfigure the Cloud CDN origin to point to a backend bucket instead of a backend service by modifying the associated Google Cloud load balancer's URL map.
  reference:
    - https://cloud.google.com/cdn/docs/using-cdn
  tags: cloud,devops,gcp,gcloud,cloud-cdn,gcp-cloud-config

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
      gcloud compute url-maps list --project $projectId --format="json(name,defaultService)"

    matchers:
      - type: word
        words:
          - 'backendServices'

    extractors:
      - type: dsl
        dsl:
          - '"Load Balancers in Project: " + projectId + " uses a backend service as CDN origin instead of a backend bucket."'
# digest: 4a0a0047304502200197e46380e5047ec5f6ff8714252ccd6a158436a5e0d048b2fd5f1c6a3b7caf022100a6a99e00284a5397987cc1ecc6ddc2f3837637e6ab68123452638e924e14eeb3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-cdn-backend-bucket-check-cloud-cdn-backend-bucket-configuration.yaml`](../../pocs/2025/2025_gcloud-cdn-backend-bucket-check-cloud-cdn-backend-bucket-configuration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/cdn/gcloud-cdn-backend-bucket.yaml
- https://docs.cloud.google.com/cdn/docs/setting-up-cdn-with-bucket
- https://docs.cloud.google.com/cdn/docs/quickstart-backend-bucket-console
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-backend-buckets-with-cloud-storage-behind-a-gcp-load-balancer/view
- https://www.reddit.com/r/googlecloud/comments/1hjfss5/setting_up_cloud_cdn/
- https://docs.cloud.google.com/load-balancing/docs/backend-bucket
- https://cloudanix.com/docs/gcp/audit/gcpcdnmonitoring/rules/cdn_backend_buckets_cdn_enabled_remediation
- https://nuclei-templates.com/vulnerability/dast/
- https://www.pulumi.com/registry/packages/gcp/api-docs/compute/backendbucket/
- https://docs.chef.io/inspec/resource_packs/gcp/google_compute_backend_bucket/
