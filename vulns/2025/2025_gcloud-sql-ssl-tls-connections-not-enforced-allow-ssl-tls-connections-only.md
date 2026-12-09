---
title: 'gcloud-sql-ssl-tls-connections-not-enforced: Allow SSL/TLS Connections Only'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud sql ssl tls connections not enforced
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-ssl-tls-connections-not-enforced.yaml
biupoc_url: https://poc.biu.life/ti/dWoYhNEC22lj9f5p67YXxXgc5KQKZvZfziXv6Z4W25RFB12OgNnsq4wJAT-tp5bYrPeEqHztjGu8WQyYxj5XMTEYcWyeLLomrnlXq8DRJe2jZNuIhpqf0IYuew
references:
- https://docs.cloud.google.com/sql/docs/mysql/configure-ssl-instance
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/allow-tls-connections-only.html
- https://stackoverflow.com/questions/50229789/enable-allow-only-ssl-connection-for-google-cloud-sql-instance-and-connect-to
- https://fabriciojorge.medium.com/ssl-tls-onnections-in-cloudsql-37250a8cab0a
- https://www.binadox.com/blog/binadox-article-enable-ssl-for-incoming-connections/
- https://serverfault.com/questions/1142715/how-do-i-configure-ssl-tls-to-connect-to-a-cloud-sql-instance
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-1
- https://www.binadox.com/blog/binadox-article-allow-tls-connections-only/
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-ssl-tls-certificates-for-cloud-sql-connections/view
- https://jfg-mysql.blogspot.com/2019/05/not-enforcing-ssl-on-cloudsql--bad-idea.html
---

# gcloud-sql-ssl-tls-connections-not-enforced: Allow SSL/TLS Connections Only

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dWoYhNEC22lj9f5p67YXxXgc5KQKZvZfziXv6Z4W25RFB12OgNnsq4wJAT-tp5bYrPeEqHztjGu8WQyYxj5XMTEYcWyeLLomrnlXq8DRJe2jZNuIhpqf0IYuew) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql ssl tls connections not enforced
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all incoming connections to your Cloud SQL database instances are encrypted with SSL/TLS to protect against eavesdropping and unauthorized access. The SSL enforcement mode must be set to "ENCRYPTED_ONLY" to enforce secure connections.

## PoC

```yaml
id: gcloud-sql-ssl-tls-connections-not-enforced

info:
  name: Allow SSL/TLS Connections Only
  author: princechaddha
  severity: medium
  description: |
    Ensure that all incoming connections to your Cloud SQL database instances are encrypted with SSL/TLS to protect against eavesdropping and unauthorized access. The SSL enforcement mode must be set to "ENCRYPTED_ONLY" to enforce secure connections.
  impact: |
    Allowing unencrypted connections can expose sensitive data to interception and increase the risk of unauthorized access.
  remediation: |
    Set the SSL enforcement mode to "ENCRYPTED_ONLY" for all Cloud SQL database instances to ensure all incoming connections use SSL/TLS encryption.
  reference:
    - https://cloud.google.com/sql/docs/mysql/configure-ssl
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,networking,security,ssl,gcp-cloud-config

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
      gcloud sql instances describe $sqlInstance --project $projectId --format="value(settings.ipConfiguration.sslMode)"

    matchers:
      - type: word
        words:
          - 'ALLOW_UNENCRYPTED_AND_ENCRYPTED'

    extractors:
      - type: dsl
        dsl:
          - '"The SQL instance " + sqlInstance + " in project " + projectId + " does not enforce SSL/TLS connections and allows unencrypted access"'
# digest: 4a0a0047304502210099dbe79a178ef1807f290c2341ac97fdb8b83392e06b4bb3e88e269aa3c73cbd022000cd1099abfac9f0774af5535a19731a7f4c9921d8da69555fa0df11f435d474:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-ssl-tls-connections-not-enforced-allow-ssl-tls-connections-only.yaml`](../../pocs/2025/2025_gcloud-sql-ssl-tls-connections-not-enforced-allow-ssl-tls-connections-only.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-ssl-tls-connections-not-enforced.yaml
- https://docs.cloud.google.com/sql/docs/mysql/configure-ssl-instance
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/allow-tls-connections-only.html
- https://stackoverflow.com/questions/50229789/enable-allow-only-ssl-connection-for-google-cloud-sql-instance-and-connect-to
- https://fabriciojorge.medium.com/ssl-tls-onnections-in-cloudsql-37250a8cab0a
- https://www.binadox.com/blog/binadox-article-enable-ssl-for-incoming-connections/
- https://serverfault.com/questions/1142715/how-do-i-configure-ssl-tls-to-connect-to-a-cloud-sql-instance
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-1
- https://www.binadox.com/blog/binadox-article-allow-tls-connections-only/
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-ssl-tls-certificates-for-cloud-sql-connections/view
- https://jfg-mysql.blogspot.com/2019/05/not-enforcing-ssl-on-cloudsql--bad-idea.html
