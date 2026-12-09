---
title: 'gcloud-unrestricted-postgresql-access: Check for Unrestricted PostgreSQL Database Access'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: gcloud unrestricted postgresql access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-postgresql-access.yaml
biupoc_url: https://poc.biu.life/ti/RxIospbfHqYCJzBuPmXzpA8U4OPvH3TWUq-jlp3_AbpGFjEdUL_DyvW2UUfyvYiPImd6OIiCSgMhxPOyc0XTaI3prk-hzP2nbpQUW1dTrLn-xHnhr1QatDk6P9yNCs4
references:
- https://docs.cloud.google.com/sql/docs/postgres/roles-and-permissions
- https://docs.cloud.google.com/sql/docs/postgres/instance-access-control
- https://cloud.google.com/sql/postgresql
- https://datablog.roman-halliday.com/index.php/2025/03/22/getting-admin-access-to-postgresql-in-gcp-using-cloud-sql-studio/
- https://goteleport.com/docs/enroll-resources/database-access/enrollment/google-cloud/postgres-cloudsql/
- https://severalnines.com/blog/cloud-vendor-deep-dive-postgresql-google-cloud-platform-gcp/
- https://cloudanix.com/docs/aws/audit/ec2monitoring/rules/unrestricted_postgresql_access
- https://trendmicro.com/cloudoneconformity/knowledge-base/gcp/CloudVPC/unrestricted-sql-server-access.html
- https://developer.konghq.com/gateway/gcp-postgres-authentication/
- https://docs.cloud.google.com/sql/docs/postgres/quotas
---

# gcloud-unrestricted-postgresql-access: Check for Unrestricted PostgreSQL Database Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RxIospbfHqYCJzBuPmXzpA8U4OPvH3TWUq-jlp3_AbpGFjEdUL_DyvW2UUfyvYiPImd6OIiCSgMhxPOyc0XTaI3prk-hzP2nbpQUW1dTrLn-xHnhr1QatDk6P9yNCs4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud unrestricted postgresql access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Google Cloud VPC network firewall rules do not allow unrestricted access (0.0.0.0/0 on TCP port 5432). Restrict PostgreSQL traffic to trusted IP addresses or IP ranges to implement the Principle of Least Privilege (POLP) and reduce the attack surface.

## PoC

```yaml
id: gcloud-unrestricted-postgresql-access

info:
  name: Check for Unrestricted PostgreSQL Database Access
  author: princechaddha
  severity: high
  description: |
    Ensure that Google Cloud VPC network firewall rules do not allow unrestricted access (0.0.0.0/0 on TCP port 5432). Restrict PostgreSQL traffic to trusted IP addresses or IP ranges to implement the Principle of Least Privilege (POLP) and reduce the attack surface.
  impact: |
    Allowing unrestricted access to TCP port 5432 exposes PostgreSQL database servers to potential brute-force or unauthorized access attacks.
  remediation: |
    Update your VPC firewall rules to allow PostgreSQL traffic only from trusted IP addresses or ranges.
  reference:
    - https://cloud.google.com/vpc/docs/firewalls
  tags: cloud,devops,gcp,gcloud,vpc,firewall,security,postgresql,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let networkName of iterate(template.networks)){
      set("networkName", networkName)
      code(3)
      set("firewallRules", template.firewallRules)
      javascript(1)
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
      gcloud compute networks list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: networks
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute firewall-rules list --filter network=$networkName --sort-by priority --format="json(name,disabled,direction,sourceRanges,allowed[].ports)"

    extractors:
      - type: json
        name: firewallRules
        internal: true
        json:
          - '.[]'

javascript:
  - code: |
      let firewallRules = template.firewallRules;
      if (typeof firewallRules === "string") {
        firewallRules = JSON.parse(firewallRules);
      }

      let insecureRules = [];
      for (let rule of firewallRules) {
        if (
          rule.disabled === false &&
          rule.direction === "INGRESS" &&
          Array.isArray(rule.sourceRanges) && rule.sourceRanges.includes("0.0.0.0/0") &&
          Array.isArray(rule.allowed) &&
          rule.allowed.some(allowed =>
            Array.isArray(allowed.ports) &&
            allowed.ports.includes("5432")
          )
        ) {
          insecureRules.push(rule.name);
        }
      }

      if (insecureRules.length > 0) {
        Export(`The firewall rules in network ${template.networkName} of project ${template.projectId} allow unrestricted PostgreSQL access: ${insecureRules.join(", ")}`);
      }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a00463044022027d1cae5fa77df064034410ddb21bef1d12598ac300701def4bb3148b8c223530220703d1083bf23862d36e2b59375267adf56744d6e4adde648bb481ca490587b9d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-unrestricted-postgresql-access-check-for-unrestricted-postgresql-database-access.yaml`](../../pocs/2025/2025_gcloud-unrestricted-postgresql-access-check-for-unrestricted-postgresql-database-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-postgresql-access.yaml
- https://docs.cloud.google.com/sql/docs/postgres/roles-and-permissions
- https://docs.cloud.google.com/sql/docs/postgres/instance-access-control
- https://cloud.google.com/sql/postgresql
- https://datablog.roman-halliday.com/index.php/2025/03/22/getting-admin-access-to-postgresql-in-gcp-using-cloud-sql-studio/
- https://goteleport.com/docs/enroll-resources/database-access/enrollment/google-cloud/postgres-cloudsql/
- https://severalnines.com/blog/cloud-vendor-deep-dive-postgresql-google-cloud-platform-gcp/
- https://cloudanix.com/docs/aws/audit/ec2monitoring/rules/unrestricted_postgresql_access
- https://trendmicro.com/cloudoneconformity/knowledge-base/gcp/CloudVPC/unrestricted-sql-server-access.html
- https://developer.konghq.com/gateway/gcp-postgres-authentication/
- https://docs.cloud.google.com/sql/docs/postgres/quotas
