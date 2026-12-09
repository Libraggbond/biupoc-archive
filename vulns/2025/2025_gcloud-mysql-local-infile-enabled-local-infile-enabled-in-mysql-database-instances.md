---
title: 'gcloud-mysql-local-infile-enabled: Local Infile Enabled in MySQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: oracle
product: gcloud-mysql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-mysql-local-infile-enabled.yaml
biupoc_url: https://poc.biu.life/ti/BLhYhYgVsXnmVhUrZj-8jjwJv8ms6JxhQTQC03JyKTuuco_hOOa9B96FiyCjmVGjAAzbGFeqh1nQoPMpOLC1NGioo7rnfDGDUHjmWQf1oNJhfcNpO7PU0Bu_83zd2Ib6
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-mysql-local-infile-enabled.yaml
- https://cloud-kb.sentinelone.com/mysql-local-infile-enabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-local-infile-flag.html
- https://aquasecurity.github.io/tfsec/v1.28.13/checks/google/sql/mysql-no-local-infile/
- https://cloud.google.com/sql/mysql
- https://dev.mysql.com/doc/refman/9.6/en/load-data-local-security.html
- https://support.syniti.com/hc/en-us/articles/13255326594199-Enabling-LOCAL-INFILE-in-MySQL
---

# gcloud-mysql-local-infile-enabled: Local Infile Enabled in MySQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BLhYhYgVsXnmVhUrZj-8jjwJv8ms6JxhQTQC03JyKTuuco_hOOa9B96FiyCjmVGjAAzbGFeqh1nQoPMpOLC1NGioo7rnfDGDUHjmWQf1oNJhfcNpO7PU0Bu_83zd2Ib6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-mysql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the local_infile database flag is disabled for your Google Cloud MySQL database instances in order to follow data security best practices. The local_infile flag allows loading data from a local file to a database table, which could pose a security risk if misused.

## PoC

```yaml
id: gcloud-mysql-local-infile-enabled

info:
  name: Local Infile Enabled in MySQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the local_infile database flag is disabled for your Google Cloud MySQL database instances in order to follow data security best practices. The local_infile flag allows loading data from a local file to a database table, which could pose a security risk if misused.
  impact: |
    Enabling the local_infile flag may lead to potential security vulnerabilities, such as unauthorized access to local files or data exfiltration.
  remediation: |
    Disable the local_infile flag in your MySQL database instance configuration to enhance security and prevent potential misuse of the feature.
  reference:
    - https://cloud.google.com/sql/docs/mysql/flags
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,mysql,gcp-cloud-config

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
      gcloud sql instances list --project $projectId --filter='DATABASE_VERSION:MYSQL*' --format="json(name)"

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
      gcloud sql instances describe asass --project gcp-templates-442409 --format=json | jq '.settings.databaseFlags // [] | map(select(.name=="local_infile")) | .[].value'

    matchers:
      - type: word
        words:
          - 'on'

    extractors:
      - type: dsl
        dsl:
          - '"The local_infile flag is enabled for MySQL instance " + sqlInstance + " in project " + projectId'
# digest: 490a00463044022051b9bfb75603d2af1c69627d3c591e30557d46292d12c39ef9fef62d958b7a7f02205af1a83963fca683cd0c376702709492311e3ff99c8e05a7aeaa18c31f389a01:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-mysql-local-infile-enabled-local-infile-enabled-in-mysql-database-instances.yaml`](../../pocs/2025/2025_gcloud-mysql-local-infile-enabled-local-infile-enabled-in-mysql-database-instances.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-mysql-local-infile-enabled.yaml
- https://cloud-kb.sentinelone.com/mysql-local-infile-enabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-local-infile-flag.html
- https://aquasecurity.github.io/tfsec/v1.28.13/checks/google/sql/mysql-no-local-infile/
- https://cloud.google.com/sql/mysql
- https://dev.mysql.com/doc/refman/9.6/en/load-data-local-security.html
- https://support.syniti.com/hc/en-us/articles/13255326594199-Enabling-LOCAL-INFILE-in-MySQL
