---
title: 'gcloud-sql-ssl-not-enforced: SSL/TLS Not Enforced for Cloud SQL Incoming Connections'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud sql ssl not enforced
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-ssl-not-enforced.yaml
biupoc_url: https://poc.biu.life/ti/hgcM8CArUSe2i1-ATunyCUIsLFbYfn5rMEihOqgvQj-IZV39jR4unZ1YESwVjCaCrAXBmHM5jWTEl7nP8n37WKi5QPVpsKn4Xi2ttouX_gxhI9D06CFx8v9LF_7SJavtvY2i
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-1
- https://www.binadox.com/blog/binadox-article-enable-ssl-for-incoming-connections/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/allow-tls-connections-only.html
- https://docs.cloud.google.com/sql/docs/mysql/configure-ssl-instance
- https://jfg-mysql.blogspot.com/2019/05/not-enforcing-ssl-on-cloudsql--bad-idea.html
- https://guides.spectralops.io/docs/d9_gcp_cry_07
- https://kloudle.com/academy/enforce-ssl-tls-for-all-incoming-connections-on-cloudsql-database-instance/
- https://fabriciojorge.medium.com/ssl-tls-onnections-in-cloudsql-37250a8cab0a
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-ssl-tls-certificates-for-cloud-sql-connections/view
- https://cloud.google.com/sql/docs/mysql/configure-ssl-instance
---

# gcloud-sql-ssl-not-enforced: SSL/TLS Not Enforced for Cloud SQL Incoming Connections

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hgcM8CArUSe2i1-ATunyCUIsLFbYfn5rMEihOqgvQj-IZV39jR4unZ1YESwVjCaCrAXBmHM5jWTEl7nP8n37WKi5QPVpsKn4Xi2ttouX_gxhI9D06CFx8v9LF_7SJavtvY2i) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql ssl not enforced
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Enforce all incoming connections to your Cloud SQL database instances to use SSL/TLS only. If the SSL/TLS protocol is not enforced for all Cloud SQL connections, clients without a valid certificate are allowed to connect to the database, leading to potential security vulnerabilities.

## PoC

```yaml
id: gcloud-sql-ssl-not-enforced

info:
  name: SSL/TLS Not Enforced for Cloud SQL Incoming Connections
  author: princechaddha
  severity: medium
  description: |
    Enforce all incoming connections to your Cloud SQL database instances to use SSL/TLS only. If the SSL/TLS protocol is not enforced for all Cloud SQL connections, clients without a valid certificate are allowed to connect to the database, leading to potential security vulnerabilities.
  impact: |
    Without SSL/TLS enforcement, Cloud SQL database connections are vulnerable to eavesdropping, tampering, and impersonation attacks, posing a significant security risk.
  remediation: |
    Enable SSL/TLS for all incoming connections to your Cloud SQL instances. Update the SSL_MODE configuration to allow only encrypted connections.
  reference:
    - https://cloud.google.com/sql/docs/mysql/configure-ssl-instance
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
      gcloud sql instances describe $sqlInstance --format="json(settings.ipConfiguration.sslMode)"

    matchers:
      - type: word
        words:
          - 'ALLOW_UNENCRYPTED_AND_ENCRYPTED'

    extractors:
      - type: dsl
        dsl:
          - '"SSL/TLS Not Enforced for incoming connections on Cloud SQL instance " + sqlInstance + " in project " + projectId'
# digest: 4a0a004730450221009d6b418d54ee98301191a173b76f193e7bfd1d6775c233720d29448898110586022076dbb04c837c0aa5d7c725d5bf95e1d6b887d193a6f9d19a37fe134b923f4c81:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-ssl-not-enforced-ssl-tls-not-enforced-for-cloud-sql-incoming-connections.yaml`](../../pocs/2025/2025_gcloud-sql-ssl-not-enforced-ssl-tls-not-enforced-for-cloud-sql-incoming-connections.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-ssl-not-enforced.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-1
- https://www.binadox.com/blog/binadox-article-enable-ssl-for-incoming-connections/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/allow-tls-connections-only.html
- https://docs.cloud.google.com/sql/docs/mysql/configure-ssl-instance
- https://jfg-mysql.blogspot.com/2019/05/not-enforcing-ssl-on-cloudsql--bad-idea.html
- https://guides.spectralops.io/docs/d9_gcp_cry_07
- https://kloudle.com/academy/enforce-ssl-tls-for-all-incoming-connections-on-cloudsql-database-instance/
- https://fabriciojorge.medium.com/ssl-tls-onnections-in-cloudsql-37250a8cab0a
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-ssl-tls-certificates-for-cloud-sql-connections/view
- https://cloud.google.com/sql/docs/mysql/configure-ssl-instance
