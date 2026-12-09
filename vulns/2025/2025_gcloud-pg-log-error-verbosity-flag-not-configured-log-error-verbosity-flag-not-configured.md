---
title: 'gcloud-pg-log-error-verbosity-flag-not-configured: Log Error Verbosity Flag Not Configured Properly for PostgreSQL Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud pg
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-error-verbosity-flag-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/YGiQlH-1X2n3e0BqEokxJ35GTy51cagEH1BOVryklzL6mPNQgTRNgSOcWUEM6Z6RA7FU2o0PlkUGzWK3qlVJiOMz_t6r770fVbVLz126K1ovpITwAPlBEeTKC-4qgt-UUOCO0NPBK4VjaJyHNBQ7BnlwHWhe5pY3h8Pq
references:
- https://www.binadox.com/blog/binadox-article-log-error-verbosity-flag-postgre-sql/
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/gcp-log-error-verbosity-db-flag-postgresql/
- https://docs.datadoghq.com/security/default_rules/def-000-0v4/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L2.audit:8c300ef94b2ca92d7ff1d1e968983362
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-statement-flag-not-configured.yaml
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://groups.google.com/g/google-cloud-sql-discuss/c/5AWwAM5lFJI/m/fa8mASvYCAAJ
---

# gcloud-pg-log-error-verbosity-flag-not-configured: Log Error Verbosity Flag Not Configured Properly for PostgreSQL Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YGiQlH-1X2n3e0BqEokxJ35GTy51cagEH1BOVryklzL6mPNQgTRNgSOcWUEM6Z6RA7FU2o0PlkUGzWK3qlVJiOMz_t6r770fVbVLz126K1ovpITwAPlBEeTKC-4qgt-UUOCO0NPBK4VjaJyHNBQ7BnlwHWhe5pY3h8Pq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud pg
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "log_error_verbosity" database flag configured for your Google Cloud PostgreSQL database instances is set to DEFAULT or to a stricter value. The "log_error_verbosity" flag determines the level of detail recorded in the server log for logged messages. Valid values are TERSE, DEFAULT, and VERBOSE, with TERSE being the most restrictive and VERBOSE providing the most detail.

## PoC

```yaml
id: gcloud-pg-log-error-verbosity-flag-not-configured

info:
  name: Log Error Verbosity Flag Not Configured Properly for PostgreSQL Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "log_error_verbosity" database flag configured for your Google Cloud PostgreSQL database instances is set to DEFAULT or to a stricter value. The "log_error_verbosity" flag determines the level of detail recorded in the server log for logged messages. Valid values are TERSE, DEFAULT, and VERBOSE, with TERSE being the most restrictive and VERBOSE providing the most detail.
  impact: |
    An improperly configured "log_error_verbosity" flag can result in either insufficient logging, which hinders troubleshooting and auditing, or excessive logging, which can impact performance and increase storage costs.
  remediation: |
    Set the "log_error_verbosity" flag to DEFAULT or a stricter value (e.g., TERSE) to balance logging detail and performance, as per your organization's logging policy.
  reference:
    - https://cloud.google.com/sql/docs/postgres/flags
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,postgresql,logging,gcp-cloud-config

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
      gcloud sql instances list --project $projectId --filter=DATABASE_VERSION:POSTGRES* --format="json(name)"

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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq -r '.settings.databaseFlags[]? | select(.name=="log_error_verbosity") | .value // "null"'

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"The log_error_verbosity flag is not configured properly or is set to an inappropriate value for PostgreSQL instance " + sqlInstance + " in project " + projectId'
# digest: 4a0a0047304502207edde3b80fb30b8b2409b209fb1c71fe7c572717a47a5fb5b6c05e9eac06d1ec0221009e3f762f132986c43d9df05aafb12dc7c45522632fbed9819be10ad27f9effbb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pg-log-error-verbosity-flag-not-configured-log-error-verbosity-flag-not-configured.yaml`](../../pocs/2025/2025_gcloud-pg-log-error-verbosity-flag-not-configured-log-error-verbosity-flag-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-error-verbosity-flag-not-configured.yaml
- https://www.binadox.com/blog/binadox-article-log-error-verbosity-flag-postgre-sql/
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/gcp-log-error-verbosity-db-flag-postgresql/
- https://docs.datadoghq.com/security/default_rules/def-000-0v4/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L2.audit:8c300ef94b2ca92d7ff1d1e968983362
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-statement-flag-not-configured.yaml
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://groups.google.com/g/google-cloud-sql-discuss/c/5AWwAM5lFJI/m/fa8mASvYCAAJ
