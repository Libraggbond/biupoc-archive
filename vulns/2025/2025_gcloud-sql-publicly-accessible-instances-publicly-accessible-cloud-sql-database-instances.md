---
title: 'gcloud-sql-publicly-accessible-instances: Publicly Accessible Cloud SQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud sql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-publicly-accessible-instances.yaml
biupoc_url: https://poc.biu.life/ti/6woS74TUOMYjZ21cmWQOAeIx06FhaCl3Ux1YP883gflgEErFG9AzXoCjYqJ5bS88Ebz4UVgNEmlzj7vWQ1RWbzsbglqdsIXxbn9Ol5x_WWwD71jvGq-mI0Eb8Ow
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/publicly-accessible-cloud-sql-instances.html
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/cloudsql-instance-publicly-accessible/
- https://docs.cloud.google.com/sql/docs/mysql/configure-ip
- https://codelabs.developers.google.com/codelabs/cloud-sql-connectivity-ips-public
- https://cloud.google.com/sql
- https://stackoverflow.com/questions/24749810/how-to-make-a-google-cloud-sql-instance-accessible-for-any-ip-address
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/sql/no-public-access/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-4
- https://cve.imfht.com/poc_detail/bfdc83ef4d0396a967c1a271bb36de53936f9a4e
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/google/sql/db-publicly-accessible.md
---

# gcloud-sql-publicly-accessible-instances: Publicly Accessible Cloud SQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6woS74TUOMYjZ21cmWQOAeIx06FhaCl3Ux1YP883gflgEErFG9AzXoCjYqJ5bS88Ebz4UVgNEmlzj7vWQ1RWbzsbglqdsIXxbn9Ol5x_WWwD71jvGq-mI0Eb8Ow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud SQL database instances are configured to accept connections only from trusted networks and IP addresses. Publicly accessible instances may expose sensitive data to unauthorized access.

## PoC

```yaml
id: gcloud-sql-publicly-accessible-instances

info:
  name: Publicly Accessible Cloud SQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Cloud SQL database instances are configured to accept connections only from trusted networks and IP addresses. Publicly accessible instances may expose sensitive data to unauthorized access.
  impact: |
    Publicly accessible database instances can lead to unauthorized access, exposing sensitive data and increasing the risk of security breaches.
  remediation: |
    Configure your Cloud SQL database instances to accept connections only from trusted IP addresses and networks by limiting access to known authorized networks.
  reference:
    - https://cloud.google.com/sql/docs/mysql/configure-ip
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,networking,security,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let sqlInstance of iterate(template.sqlInstances)){
      set("sqlInstance", sqlInstance)
      code(3)
      code(4)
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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq -r '.settings.ipConfiguration.ipv4Enabled // "null"'

    matchers:
      - type: word
        words:
          - 'true'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - '"The SQL instance " + sqlInstance + " in project " + projectId + " is configured with a public IP address"'

  - engine:
      - sh
      - bash
    source: |
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq -r '.settings.ipConfiguration.authorizedNetworks[]?.value // "null"'

    matchers:
      - type: word
        words:
          - '0.0.0.0/0'

    extractors:
      - type: dsl
        dsl:
          - '"The SQL instance " + sqlInstance + " in project " + projectId + " allows access from 0.0.0.0/0, making it publicly accessible"'
# digest: 4b0a004830460221009fc7d3bbc2bddecbd9964de5ba1974efd38e90efb62540a4df4479b107f438ca022100e25f2584bf8f7446e73274be96b3b2c4f5bdf782134c8f2ea49f0c8d31883ef8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-publicly-accessible-instances-publicly-accessible-cloud-sql-database-instances.yaml`](../../pocs/2025/2025_gcloud-sql-publicly-accessible-instances-publicly-accessible-cloud-sql-database-instances.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-publicly-accessible-instances.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/publicly-accessible-cloud-sql-instances.html
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/cloudsql-instance-publicly-accessible/
- https://docs.cloud.google.com/sql/docs/mysql/configure-ip
- https://codelabs.developers.google.com/codelabs/cloud-sql-connectivity-ips-public
- https://cloud.google.com/sql
- https://stackoverflow.com/questions/24749810/how-to-make-a-google-cloud-sql-instance-accessible-for-any-ip-address
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/sql/no-public-access/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-4
- https://cve.imfht.com/poc_detail/bfdc83ef4d0396a967c1a271bb36de53936f9a4e
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/google/sql/db-publicly-accessible.md
