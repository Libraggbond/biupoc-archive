---
title: 'gcloud-postgresql-log-hostname-disabled: Log Hostname Flag Disabled for PostgreSQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud postgresql log hostname disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-postgresql-log-hostname-disabled.yaml
biupoc_url: https://poc.biu.life/ti/sw5EsNC_nBoZadapfMdjdo6b8NHWsMj9jdglW2HMakVgd8KPC7ifI9FblpYwtnBMiRGCoanFKpqqT72I5sIh6grE2bpAbHRy9_vxnSZRlf8eHxNeK4bg9zKVAG7M0pvICkWlUBIbxQsKlA
references:
- https://avd.aquasec.com/misconfig/google/sql/postgresql-log-hostname-flag-enabled/
- https://www.binadox.com/blog/binadox-article-enable-log-hostname-flag/
- https://docs.datadoghq.com/security/default_rules/def-000-p76/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L1.audit:3992c9bc0d3843c3c85c1c909b43505d
- https://cve.imfht.com/poc_detail/a1a35dae2d4326afae4df75fcf417937a416e0e5?lang=en
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-postgresql-log-checkpoints-disabled.yaml
- https://www.cloudanix.com/misconfig/gcp/gcpsqlmonitoring
- https://docs.cloud.google.com/sql/docs/postgres/flags
---

# gcloud-postgresql-log-hostname-disabled: Log Hostname Flag Disabled for PostgreSQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sw5EsNC_nBoZadapfMdjdo6b8NHWsMj9jdglW2HMakVgd8KPC7ifI9FblpYwtnBMiRGCoanFKpqqT72I5sIh6grE2bpAbHRy9_vxnSZRlf8eHxNeK4bg9zKVAG7M0pvICkWlUBIbxQsKlA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud postgresql log hostname disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "log_hostname" database flag is enabled for your Google Cloud PostgreSQL database instances in order to assist with incident response and tracking usage in an environment utilizing dynamic IP addresses. There is a potential cost to server performance caused by hostname logging.

## PoC

```yaml
id: gcloud-postgresql-log-hostname-disabled

info:
  name: Log Hostname Flag Disabled for PostgreSQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "log_hostname" database flag is enabled for your Google Cloud PostgreSQL database instances in order to assist with incident response and tracking usage in an environment utilizing dynamic IP addresses. There is a potential cost to server performance caused by hostname logging.
  impact: |
    If the "log_hostname" flag is disabled, tracking and responding to incidents in dynamic IP address environments becomes more challenging, reducing the visibility of database activity and increasing the risk of undetected malicious activity.
  remediation: |
    Enable the "log_hostname" database flag for all PostgreSQL database instances in your Google Cloud environment to ensure proper logging and traceability.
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
      gcloud sql instances describe $sqlInstance --project=$projectId --format=json | jq '.settings.databaseFlags // [] | map(select(.name=="log_hostname")) | .[].value'

    matchers:
      - type: word
        words:
          - 'off'

    extractors:
      - type: dsl
        dsl:
          - '"Log Hostname flag is disabled for PostgreSQL instance: " + sqlInstance + " in project: " + projectId'
# digest: 4a0a0047304502200a50d2d4306baf7cfef1c9e360183e9206518794f0c0bd110af27e6d81c28fcf022100d435890fbffc6ab9b4073f08b5c81512aa2b8c2a3564d38c3764db360acb096b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-postgresql-log-hostname-disabled-log-hostname-flag-disabled-for-postgresql-database.yaml`](../../pocs/2025/2025_gcloud-postgresql-log-hostname-disabled-log-hostname-flag-disabled-for-postgresql-database.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-postgresql-log-hostname-disabled.yaml
- https://avd.aquasec.com/misconfig/google/sql/postgresql-log-hostname-flag-enabled/
- https://www.binadox.com/blog/binadox-article-enable-log-hostname-flag/
- https://docs.datadoghq.com/security/default_rules/def-000-p76/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L1.audit:3992c9bc0d3843c3c85c1c909b43505d
- https://cve.imfht.com/poc_detail/a1a35dae2d4326afae4df75fcf417937a416e0e5?lang=en
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-postgresql-log-checkpoints-disabled.yaml
- https://www.cloudanix.com/misconfig/gcp/gcpsqlmonitoring
- https://docs.cloud.google.com/sql/docs/postgres/flags
