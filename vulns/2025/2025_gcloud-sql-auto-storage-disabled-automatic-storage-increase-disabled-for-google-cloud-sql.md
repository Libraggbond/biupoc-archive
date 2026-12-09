---
title: 'gcloud-sql-auto-storage-disabled: Automatic Storage Increase Disabled for Google Cloud SQL Instances'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Google Cloud SQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-auto-storage-disabled.yaml
biupoc_url: https://poc.biu.life/ti/1tYpdEnUlJPV5JTnCi9eIpkk3yi-NrQ_0VgsgfUDmnte_9WnvV7t41iavhwfBj_lTapW1-nAzRWCcrJYocI5QxJeFGLso2DtHOCpaHcRXr06WjtsJNyJkDSrTzU0BAUDcpW69aOCBo9XSma4
references:
- https://cloud-kb.sentinelone.com/sql-automatic-storage-increase-disabled
- https://cloud.google.com/blog/products/gcp/digging-in-on-cloud-sql-automatic-storage-increases
- https://docs.cloud.google.com/sql/docs/mysql/instance-settings
- https://cve.imfht.com/poc_detail/b6b9f9941430316d26fc215682e0e93dfc708bf7
- https://www.binadox.com/blog/binadox-article-enable-automatic-storage-increase/
- https://oneuptime.com/blog/post/2026-02-17-how-to-resolve-cloud-sql-instance-storage-full-and-automatic-storage-increase-failures/view
- https://cloud.google.com/sql/docs/mysql/instance-settings#automatic-storage-increase-2ndgen
---

# gcloud-sql-auto-storage-disabled: Automatic Storage Increase Disabled for Google Cloud SQL Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1tYpdEnUlJPV5JTnCi9eIpkk3yi-NrQ_0VgsgfUDmnte_9WnvV7t41iavhwfBj_lTapW1-nAzRWCcrJYocI5QxJeFGLso2DtHOCpaHcRXr06WjtsJNyJkDSrTzU0BAUDcpW69aOCBo9XSma4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Google Cloud SQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Automatic Storage Increase feature is enabled for your production Google Cloud SQL database instances. This feature prevents database servers from running out of storage space and becoming read-only, disrupting normal operations. When a database instance runs out of available space, it can drop existing connections and cause downtime, potentially violating the Google Cloud SQL Service Level Agreement (SLA).

## PoC

```yaml
id: gcloud-sql-auto-storage-disabled

info:
  name: Automatic Storage Increase Disabled for Google Cloud SQL Instances
  author: princechaddha
  severity: high
  description: |
    Ensure that the Automatic Storage Increase feature is enabled for your production Google Cloud SQL database instances. This feature prevents database servers from running out of storage space and becoming read-only, disrupting normal operations. When a database instance runs out of available space, it can drop existing connections and cause downtime, potentially violating the Google Cloud SQL Service Level Agreement (SLA).
  impact: |
    If Automatic Storage Increase is disabled, Cloud SQL database instances may run out of space, leading to service disruptions, dropped connections, and downtime.
  remediation: |
    Enable the Automatic Storage Increase feature for your Google Cloud SQL database instances to prevent storage exhaustion and ensure uninterrupted operations.
  reference:
    - https://cloud.google.com/sql/docs/overview#automatic-storage-increase
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,gcp-cloud-config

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
      gcloud sql instances describe $sqlInstance --format="value(settings.storageAutoResize)"

    matchers:
      - type: word
        words:
          - 'False'
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Automatic Storage Increase is disabled for SQL instance " + sqlInstance + " in project " + projectId'
# digest: 490a00463044022034f0b736298bed60d74658f208392e24b52d8aa2b1ff2dc509a5c17b3ff9221402200b12677cba62b9a83955fc3c86e3c8c022578c953fc176c8ad637f64c6c20f35:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-auto-storage-disabled-automatic-storage-increase-disabled-for-google-cloud-sql.yaml`](../../pocs/2025/2025_gcloud-sql-auto-storage-disabled-automatic-storage-increase-disabled-for-google-cloud-sql.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-auto-storage-disabled.yaml
- https://cloud-kb.sentinelone.com/sql-automatic-storage-increase-disabled
- https://cloud.google.com/blog/products/gcp/digging-in-on-cloud-sql-automatic-storage-increases
- https://docs.cloud.google.com/sql/docs/mysql/instance-settings
- https://cve.imfht.com/poc_detail/b6b9f9941430316d26fc215682e0e93dfc708bf7
- https://www.binadox.com/blog/binadox-article-enable-automatic-storage-increase/
- https://oneuptime.com/blog/post/2026-02-17-how-to-resolve-cloud-sql-instance-storage-full-and-automatic-storage-increase-failures/view
- https://cloud.google.com/sql/docs/mysql/instance-settings#automatic-storage-increase-2ndgen
