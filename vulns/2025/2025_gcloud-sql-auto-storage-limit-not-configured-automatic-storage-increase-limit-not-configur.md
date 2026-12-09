---
title: 'gcloud-sql-auto-storage-limit-not-configured: Automatic Storage Increase Limit Not Configured for Cloud SQL'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud sql auto storage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-auto-storage-limit-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/6LMr370GIBpkCM7tSzkt0waEfMhmA9g9fIpljJNkXHAbDVK3iGX-GyLA9SZDteqH1jETUFXmcXA_pS2aTySBhJFrds_rULyJjbBwjenRvlopPFd8GPFwhf2fg4WoAANg1IpqGjFLtfCtKzw8Fdgo
references:
- https://cloud.google.com/blog/products/gcp/digging-in-on-cloud-sql-automatic-storage-increases
- https://oneuptime.com/blog/post/2026-02-17-how-to-resolve-cloud-sql-instance-storage-full-and-automatic-storage-increase-failures/view
- https://www.binadox.com/blog/binadox-article-automatic-storage-increase-limit/
- https://github.com/hashicorp/terraform-provider-google/issues/8285
- https://docs.cloud.google.com/sql/docs/mysql/instance-settings
- https://cloud.google.com/sql/docs/mysql/instance-settings
- https://oneuptime.com/blog/post/2026-02-17-how-to-resize-a-cloud-sql-instance-without-downtime/view
- https://www.binadox.com/blog/binadox-article-enable-automatic-storage-increase/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/automatic-storage-increase-limit.html
---

# gcloud-sql-auto-storage-limit-not-configured: Automatic Storage Increase Limit Not Configured for Cloud SQL

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6LMr370GIBpkCM7tSzkt0waEfMhmA9g9fIpljJNkXHAbDVK3iGX-GyLA9SZDteqH1jETUFXmcXA_pS2aTySBhJFrds_rULyJjbBwjenRvlopPFd8GPFwhf2fg4WoAANg1IpqGjFLtfCtKzw8Fdgo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql auto storage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an optimal limit is configured for the Automatic Storage Increase feature within your Cloud SQL database instance settings to avoid unexpected charges on your Google Cloud bill. Having no limit or an excessively high limit for this feature can lead to unplanned costs.

## PoC

```yaml
id: gcloud-sql-auto-storage-limit-not-configured

info:
  name: Automatic Storage Increase Limit Not Configured for Cloud SQL
  author: princechaddha
  severity: medium
  description: |
    Ensure that an optimal limit is configured for the Automatic Storage Increase feature within your Cloud SQL database instance settings to avoid unexpected charges on your Google Cloud bill. Having no limit or an excessively high limit for this feature can lead to unplanned costs.
  impact: |
    Without an appropriate storage increase limit, unexpected charges may occur due to unlimited or excessive storage usage.
  remediation: |
    Configure an appropriate limit for the Automatic Storage Increase feature in your Cloud SQL database instance settings to control costs and maintain predictability.
  reference:
    - https://cloud.google.com/sql/docs/configure-storage
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,storage,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let sqlInstance of iterate(template.sqlInstances)){
      set("sqlInstance", sqlInstance)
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
      gcloud sql instances list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: sqlInstances
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud sql instances describe $sqlInstance --project $projectId --format="value(settings.storageAutoResizeLimit)" | jq -r 'if . == null then "null" else . end'

    matchers:
      - type: word
        words:
          - '0'

    extractors:
      - type: dsl
        dsl:
          - '"The automatic storage increase limit is not configured or is set to unlimited for SQL instance " + sqlInstance + " in project " + projectId'
# digest: 4b0a00483046022100b26ac96f4aab4b4a81d0c3934e30687a7d49844f891baa52c42ddedba6f29cbf0221008d032141e08cfa8e40614987576b6ac27a59fdd3423c8d577d91f03f989e58c6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-auto-storage-limit-not-configured-automatic-storage-increase-limit-not-configur.yaml`](../../pocs/2025/2025_gcloud-sql-auto-storage-limit-not-configured-automatic-storage-increase-limit-not-configur.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-auto-storage-limit-not-configured.yaml
- https://cloud.google.com/blog/products/gcp/digging-in-on-cloud-sql-automatic-storage-increases
- https://oneuptime.com/blog/post/2026-02-17-how-to-resolve-cloud-sql-instance-storage-full-and-automatic-storage-increase-failures/view
- https://www.binadox.com/blog/binadox-article-automatic-storage-increase-limit/
- https://github.com/hashicorp/terraform-provider-google/issues/8285
- https://docs.cloud.google.com/sql/docs/mysql/instance-settings
- https://cloud.google.com/sql/docs/mysql/instance-settings
- https://oneuptime.com/blog/post/2026-02-17-how-to-resize-a-cloud-sql-instance-without-downtime/view
- https://www.binadox.com/blog/binadox-article-enable-automatic-storage-increase/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/automatic-storage-increase-limit.html
