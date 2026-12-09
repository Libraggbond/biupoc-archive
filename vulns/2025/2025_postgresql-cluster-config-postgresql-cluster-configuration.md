---
title: 'postgresql-cluster-config: PostgreSQL Cluster - Configuration'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: postgresql-cluster-config
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/postgresql-cluster-config.yaml
biupoc_url: https://poc.biu.life/ti/nO81qR4OH3gfoV0qv-xENQhfyjBQ6S1UxUe0dXdYodBaYLsDWhSjy9ddoPRiFa9JILr-EexB4DSz_AWDwFF-_l7S7L22N98IdA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/postgresql-cluster-config.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://cve.imfht.com/poc_detail/127594864421e7b2669b54ac7691a9f64fc02376
- https://www.postgresql.org/docs/current/creating-cluster.html
- https://www.instaclustr.com/education/postgresql/postgresql-cluster-hands-on-guide-setup-optimization-and-monitoring/
- https://cloudnative-pg.io/documentation/1.17/postgresql_conf/
- https://planetscale.com/docs/postgres/cluster-configuration
- https://www.crunchydata.com/blog/effective-postgres-cluster-config-and-management-using-pgo-v5.1
- https://docs.wire.com/latest/how-to/administrate/postgresql-cluster.html
---

# postgresql-cluster-config: PostgreSQL Cluster - Configuration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nO81qR4OH3gfoV0qv-xENQhfyjBQ6S1UxUe0dXdYodBaYLsDWhSjy9ddoPRiFa9JILr-EexB4DSz_AWDwFF-_l7S7L22N98IdA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：postgresql-cluster-config
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

PostgreSQL Cluster Configuration Page was detected and appeared to be accessible without authentication.

## PoC

```yaml
id: postgresql-cluster-config

info:
  name: PostgreSQL Cluster - Configuration
  author: DhiyaneshDk
  severity: high
  description: |
    PostgreSQL Cluster Configuration Page was detected and appeared to be accessible without authentication.
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"postmaster_start_time"
  tags: postgresql,misconfig,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "postgresql","loop_wait")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a0047304502200f12d9d304bd4fff4c5b6f4bc071384af1064317f072ed7b3ef6356e13fdab42022100871c78556fa96cf323501f47123c514adac1d4a87e56cece5f670ba6e952b105:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_postgresql-cluster-config-postgresql-cluster-configuration.yaml`](../../pocs/2025/2025_postgresql-cluster-config-postgresql-cluster-configuration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/postgresql-cluster-config.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/postgresql-cluster-config.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://cve.imfht.com/poc_detail/127594864421e7b2669b54ac7691a9f64fc02376
- https://www.postgresql.org/docs/current/creating-cluster.html
- https://www.instaclustr.com/education/postgresql/postgresql-cluster-hands-on-guide-setup-optimization-and-monitoring/
- https://cloudnative-pg.io/documentation/1.17/postgresql_conf/
- https://planetscale.com/docs/postgres/cluster-configuration
- https://www.crunchydata.com/blog/effective-postgres-cluster-config-and-management-using-pgo-v5.1
- https://docs.wire.com/latest/how-to/administrate/postgresql-cluster.html
