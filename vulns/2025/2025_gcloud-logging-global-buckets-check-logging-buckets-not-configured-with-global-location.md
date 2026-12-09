---
title: 'gcloud-logging-global-buckets-check: Logging Buckets Not Configured with Global Location'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/logging/gcloud-global-logging-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/C5LmM2zT_aKS6euZPeRQbrmS3CNg835gZu603mmlO45JAbCHiQAPYyKlHYX7fyZORKWh8lQrlGEeGVGgRma3lB9Jd_KlaPwnfAnlfRk99op2Ziwb2FA5oAmrUilGESMjrxk
references:
- https://docs.cloud.google.com/logging/docs/buckets
- https://cloud.google.com/blog/products/management-tools/cloud-logging-adds-log-buckets-feature
- https://docs.cloud.google.com/logging/docs/regionalized-logs
- https://docs.cloud.google.com/logging/docs/region-support
- https://www.binadox.com/blog/binadox-article-enable-global-logging/
- https://cloud.google.com/logging/docs/buckets#custom-retention
- https://oneuptime.com/blog/post/2026-02-17-how-to-create-and-configure-custom-log-buckets-in-cloud-logging/view
- https://googlecloudarchitect.us/centralized-logging-in-gcp/
---

# gcloud-logging-global-buckets-check: Logging Buckets Not Configured with Global Location

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C5LmM2zT_aKS6euZPeRQbrmS3CNg835gZu603mmlO45JAbCHiQAPYyKlHYX7fyZORKWh8lQrlGEeGVGgRma3lB9Jd_KlaPwnfAnlfRk99op2Ziwb2FA5oAmrUilGESMjrxk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Cloud Logging buckets are configured with a global location scope to ensure centralized log management and consistent access control.

## PoC

```yaml
id: gcloud-logging-global-buckets-check

info:
  name: Logging Buckets Not Configured with Global Location
  author: princechaddha
  severity: medium
  description: |
    Checks if Cloud Logging buckets are configured with a global location scope to ensure centralized log management and consistent access control.
  impact: |
    Logging buckets not configured with a global location can result in fragmented log storage and difficulty in maintaining centralized logging practices.
  remediation: |
    Update Cloud Logging buckets to use the global location scope to enable centralized logging across all regions.
  reference:
    - https://cloud.google.com/logging/docs/export/configure_export_v2
  tags: cloud,devops,gcp,gcloud,google-cloud-logging,logging-buckets,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for (let bucket of template.buckets) {
      set("bucket", bucket);
      javascript(1);
    }}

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
      gcloud logging buckets list --project $projectId --format="json(name,location)"

    extractors:
      - type: json
        name: buckets
        internal: true
        json:
          - '.[].name'

javascript:
  - code: |
        bucket = template.bucket
        if (!bucket.includes('/global/')) {
          let result = `Bucket '${bucket}' is not configured with a global location.`;
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a0047304502210089ceb690c37e7afa99402d1f262734f8219129e212f2a5922475458799bd197e022075143acc7f17ad79b6a6d61b134cea2d5c887f6a8db3b30ad81fe1505b6ba7b1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-logging-global-buckets-check-logging-buckets-not-configured-with-global-location.yaml`](../../pocs/2025/2025_gcloud-logging-global-buckets-check-logging-buckets-not-configured-with-global-location.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/logging/gcloud-global-logging-not-enabled.yaml
- https://docs.cloud.google.com/logging/docs/buckets
- https://cloud.google.com/blog/products/management-tools/cloud-logging-adds-log-buckets-feature
- https://docs.cloud.google.com/logging/docs/regionalized-logs
- https://docs.cloud.google.com/logging/docs/region-support
- https://www.binadox.com/blog/binadox-article-enable-global-logging/
- https://cloud.google.com/logging/docs/buckets#custom-retention
- https://oneuptime.com/blog/post/2026-02-17-how-to-create-and-configure-custom-log-buckets-in-cloud-logging/view
- https://googlecloudarchitect.us/centralized-logging-in-gcp/
