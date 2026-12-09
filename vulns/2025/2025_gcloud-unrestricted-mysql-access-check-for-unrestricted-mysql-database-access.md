---
title: 'gcloud-unrestricted-mysql-access: Check for Unrestricted MySQL Database Access'
cve: ''
severity: 高危
type: ''
vendor: oracle
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-mysql-access.yaml
biupoc_url: https://poc.biu.life/ti/yxr-FSzmbQhh9P9azVOUYo61Tbbwa-Jlo-gdR1jZsTERZiBzeK77GQJSYyMQc3PjbuebvC0vaSPI5cyxUb7dz4_PvjfAE3NtS6ikzSzUdwf9bftJXCZij9CS
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/unrestricted-my-sql-access.html
- https://www.binadox.com/blog/binadox-article-unrestricted-my-sql-access/
- https://docs.cloud.google.com/sql/docs/mysql/instance-access-control
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-mysql-access.html
- https://cloud.google.com/mysql/cloudsql-setup
- https://docs.cloud.google.com/compute/docs/instances/mysql/mysql-remote-access
- https://goteleport.com/docs/enroll-resources/database-access/enrollment/google-cloud/mysql-cloudsql/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-mysql-access.html
---

# gcloud-unrestricted-mysql-access: Check for Unrestricted MySQL Database Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yxr-FSzmbQhh9P9azVOUYo61Tbbwa-Jlo-gdR1jZsTERZiBzeK77GQJSYyMQc3PjbuebvC0vaSPI5cyxUb7dz4_PvjfAE3NtS6ikzSzUdwf9bftJXCZij9CS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Google Cloud VPC network firewall rules do not allow unrestricted access (0.0.0.0/0 on TCP port 3306). Restrict MySQL traffic to trusted IP addresses or IP ranges to reduce the attack surface and enhance security.

## PoC

```yaml
id: gcloud-unrestricted-mysql-access

info:
  name: Check for Unrestricted MySQL Database Access
  author: princechaddha
  severity: high
  description: |
    Ensure that Google Cloud VPC network firewall rules do not allow unrestricted access (0.0.0.0/0 on TCP port 3306). Restrict MySQL traffic to trusted IP addresses or IP ranges to reduce the attack surface and enhance security.
  impact: |
    Allowing unrestricted access to TCP port 3306 exposes MySQL database servers to potential brute-force or unauthorized access attacks.
  remediation: |
    Update your VPC firewall rules to allow MySQL traffic only from trusted IP addresses or ranges.
  reference:
    - https://cloud.google.com/vpc/docs/firewalls
  tags: cloud,devops,gcp,gcloud,vpc,firewall,security,mysql,gcp-cloud-config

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
            allowed.ports.includes("3306")
          )
        ) {
          insecureRules.push(rule.name);
        }
      }

      if (insecureRules.length > 0) {
        Export(`The firewall rules in network ${template.networkName} of project ${template.projectId} allow unrestricted MySQL access: ${insecureRules.join(", ")}`);
      }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a00463044022044f64c46483952cfe5484f70c196f33d7a1f0084ee0ea4e169f9f400ad8de1f202200df0ab360649ed6609e8df258ac4f3527d088ae68e16dea93cbfbe48fe7896f6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-unrestricted-mysql-access-check-for-unrestricted-mysql-database-access.yaml`](../../pocs/2025/2025_gcloud-unrestricted-mysql-access-check-for-unrestricted-mysql-database-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-mysql-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/unrestricted-my-sql-access.html
- https://www.binadox.com/blog/binadox-article-unrestricted-my-sql-access/
- https://docs.cloud.google.com/sql/docs/mysql/instance-access-control
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-mysql-access.html
- https://cloud.google.com/mysql/cloudsql-setup
- https://docs.cloud.google.com/compute/docs/instances/mysql/mysql-remote-access
- https://goteleport.com/docs/enroll-resources/database-access/enrollment/google-cloud/mysql-cloudsql/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-mysql-access.html
