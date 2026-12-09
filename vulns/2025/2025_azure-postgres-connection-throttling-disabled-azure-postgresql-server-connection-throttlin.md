---
title: 'azure-postgres-connection-throttling-disabled: Azure PostgreSQL Server Connection Throttling Disabled'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: Azure PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-connection-throttling-disabled.yaml
biupoc_url: https://poc.biu.life/ti/UV-XI8gNhndRLDcs9mu3BlZ4HBbO5OE5CT2Hq_VZOm5p7iA_-r8VkjAbNFFnAxocoBu5zipZFPxa1dDEgU3xuiJgW9s7l-qqL9gMl7rBp83a0GPZYQydEoLB6gWbQBAIdZafyQ
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/connection-throttling.html
- https://www.azadvertizer.net/azpolicyadvertizer/5345bb39-67dc-4960-a1bf-427e16b9a0bd.html
- https://learn.microsoft.com/en-us/azure/postgresql/configure-maintain/concepts-limits
- https://www.binadox.com/blog/binadox-article-enable-connection-throttling-for-postgres-flexible-servers/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/enable-connection-throttling-for-postgres-flexible-servers.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/azure/database/postgres-configuration-connection-throttling/
- https://avd.aquasec.com/misconfig/azure/postgresql-server/postgresql-flexible-server-connection-throttling-enabled/
- https://learn.microsoft.com/en-us/azure/postgresql/security/security-azure-policy
- https://support.kawach.ai/checks/azure/postgresql-flexible-servers/enable-connection-throttling/
---

# azure-postgres-connection-throttling-disabled: Azure PostgreSQL Server Connection Throttling Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UV-XI8gNhndRLDcs9mu3BlZ4HBbO5OE5CT2Hq_VZOm5p7iA_-r8VkjAbNFFnAxocoBu5zipZFPxa1dDEgU3xuiJgW9s7l-qqL9gMl7rBp83a0GPZYQydEoLB6gWbQBAIdZafyQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "connection_throttling" server parameter is enabled for all PostgreSQL database servers provisioned within your Microsoft Azure cloud account. The "connection_throttling" parameter enables temporary connection throttling per IP address for too many invalid login failures.

## PoC

```yaml
id: azure-postgres-connection-throttling-disabled
info:
  name: Azure PostgreSQL Server Connection Throttling Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that "connection_throttling" server parameter is enabled for all PostgreSQL database servers provisioned within your Microsoft Azure cloud account. The "connection_throttling" parameter enables temporary connection throttling per IP address for too many invalid login failures.
  impact: |
    Disabling the "connection_throttling" server parameter exposes your PostgreSQL databases to potential brute force or DDoS attacks by not limiting the rate of failed login attempts.
  remediation: |
    Enable the "connection_throttling" server parameter on your Azure PostgreSQL servers to prevent excessive failed login attempts and mitigate potential attacks.
  reference:
    - https://docs.microsoft.com/en-us/azure/postgresql/concepts-server-parameters
  tags: cloud,devops,azure,microsoft,postgresql,azure-cloud-config

flow: |
  code(1);
  for (let ServerData of iterate(template.serverList)) {
    ServerData = JSON.parse(ServerData);
    set("name", ServerData.name);
    set("resourceGroup", ServerData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az postgres server list --output json --query '[*].{"name":name,"resourceGroup":resourceGroup}'

    extractors:
      - type: json
        name: serverList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az postgres server configuration show --server-name "$name" --resource-group "$resourceGroup" --name connection_throttling --query 'value'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'off'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " has connection throttling disabled"'
# digest: 4b0a00483046022100ab6d91fa46318129f1b571c113c8149e882eab80fe403024bea66ccbf74e41af022100c40dc6bef2134c8e1146942d8c36bdfb8795008412c46192e2dab3408b23c830:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-postgres-connection-throttling-disabled-azure-postgresql-server-connection-throttlin.yaml`](../../pocs/2025/2025_azure-postgres-connection-throttling-disabled-azure-postgresql-server-connection-throttlin.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgres-connection-throttling-disabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/connection-throttling.html
- https://www.azadvertizer.net/azpolicyadvertizer/5345bb39-67dc-4960-a1bf-427e16b9a0bd.html
- https://learn.microsoft.com/en-us/azure/postgresql/configure-maintain/concepts-limits
- https://www.binadox.com/blog/binadox-article-enable-connection-throttling-for-postgres-flexible-servers/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/enable-connection-throttling-for-postgres-flexible-servers.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/azure/database/postgres-configuration-connection-throttling/
- https://avd.aquasec.com/misconfig/azure/postgresql-server/postgresql-flexible-server-connection-throttling-enabled/
- https://learn.microsoft.com/en-us/azure/postgresql/security/security-azure-policy
- https://support.kawach.ai/checks/azure/postgresql-flexible-servers/enable-connection-throttling/
