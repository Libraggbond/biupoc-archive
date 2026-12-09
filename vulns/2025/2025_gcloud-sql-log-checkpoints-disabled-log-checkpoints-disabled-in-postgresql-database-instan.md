---
title: 'gcloud-sql-log-checkpoints-disabled: Log Checkpoints Disabled in PostgreSQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud sql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-log-checkpoints-disabled.yaml
biupoc_url: https://poc.biu.life/ti/BTv03nJRNzdwNtC-ZRAFifnUyhID2SLcrwlQVNO5ter9HCzKddOiOj-hrgi4Gzq3gLHul1HGqEss8gXh7mW9XH-wBTn-KerU7afD0Fb9znYOrG8H7Ih58mnNYeUtl8lV20RINZyf
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-postgresql-log-checkpoints-disabled.yaml
- https://cloud-kb.sentinelone.com/migration/postgresql-checkpoint-logs-disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-2
- https://www.binadox.com/blog/binadox-article-enable-log-checkpoints-parameter/
- https://www.binadox.com/blog/binadox-article-enable-log-checkpoints-flag/
- https://www.cloudanix.com/misconfig/gcp/gcpsqlmonitoring
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-database-flags-for-cloud-sql-postgresql-instances/view
- https://cve.imfht.com/poc_detail/77ce68fbc23b213e72d596a98552146ce37fc657
---

# gcloud-sql-log-checkpoints-disabled: Log Checkpoints Disabled in PostgreSQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BTv03nJRNzdwNtC-ZRAFifnUyhID2SLcrwlQVNO5ter9HCzKddOiOj-hrgi4Gzq3gLHul1HGqEss8gXh7mW9XH-wBTn-KerU7afD0Fb9znYOrG8H7Ih58mnNYeUtl8lV20RINZyf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "log_checkpoints" database flag is enabled for your Google Cloud PostgreSQL database instances. The "log_checkpoints" flag allows checkpoints and restart points to be logged and included within the PostgreSQL server log.

## PoC

```yaml
id: gcloud-sql-log-checkpoints-disabled

info:
  name: Log Checkpoints Disabled in PostgreSQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "log_checkpoints" database flag is enabled for your Google Cloud PostgreSQL database instances. The "log_checkpoints" flag allows checkpoints and restart points to be logged and included within the PostgreSQL server log.
  impact: |
    Without enabling "log_checkpoints", crucial log data related to checkpoints and restart points will not be captured, making it difficult to monitor and troubleshoot PostgreSQL database performance and issues.
  remediation: |
    Enable the "log_checkpoints" flag for PostgreSQL database instances to ensure logging of checkpoints and restart points for better observability.
  reference:
    - https://cloud.google.com/sql/docs/postgres/configure-instance-settings
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,postgresql,gcp-cloud-config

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
      gcloud sql instances list --project $projectId --filter='DATABASE_VERSION:POSTGRES*' --format="json(name)"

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
      gcloud sql instances describe $sqlInstance --format=json | jq '.settings.databaseFlags // [] | map(select(.name == "log_checkpoints")) | .[0]?.value'

    matchers:
      - type: word
        words:
          - 'off'

    extractors:
      - type: dsl
        dsl:
          - '"Log Checkpoints flag is disabled in PostgreSQL instance: " + sqlInstance + " in project: " + projectId'
# digest: 4a0a004730450221008cf3769178c9c1f1a64439433e5084956ab37193ce4e548abbe7ec1926e96bc502202109edd86c07ad806b0231c89b7eb988692814620a613b4f4b01c5e69d0609a0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-log-checkpoints-disabled-log-checkpoints-disabled-in-postgresql-database-instan.yaml`](../../pocs/2025/2025_gcloud-sql-log-checkpoints-disabled-log-checkpoints-disabled-in-postgresql-database-instan.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-log-checkpoints-disabled.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-postgresql-log-checkpoints-disabled.yaml
- https://cloud-kb.sentinelone.com/migration/postgresql-checkpoint-logs-disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-2
- https://www.binadox.com/blog/binadox-article-enable-log-checkpoints-parameter/
- https://www.binadox.com/blog/binadox-article-enable-log-checkpoints-flag/
- https://www.cloudanix.com/misconfig/gcp/gcpsqlmonitoring
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-database-flags-for-cloud-sql-postgresql-instances/view
- https://cve.imfht.com/poc_detail/77ce68fbc23b213e72d596a98552146ce37fc657
