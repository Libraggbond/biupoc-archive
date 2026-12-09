---
title: 'gcloud-unrestricted-sqlserver-access: Check for Unrestricted SQL Server Access'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: gcloud-unrestricted-sqlserver-access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-sqlserver-access.yaml
biupoc_url: https://poc.biu.life/ti/lSIHdYPNoMkIXwV4gq2A1m_zmMWeyR_dkmGVnPFTmIQFFd8PUDbrlPR0X2FVttRWYj7gsN1foYwUyuuDDwwRahlh2YW7mgnbqC1hD5RnnkEnH3RlMFEv
references:
- https://trendmicro.com/cloudoneconformity/knowledge-base/gcp/CloudVPC/unrestricted-sql-server-access.html
- https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/CloudVPC/unrestricted-sql-server-access.html
- https://cve.imfht.com/poc_detail/605f54fe6307ad7ad4e3ad93db5f778387adbedf?lang=en
- https://cve.imfht.com/poc_detail/605f54fe6307ad7ad4e3ad93db5f778387adbedf
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/
- https://docs.trendmicro.com/en-us/documentation/article/trend-micro-cloud-one-main-updates-week-ending-08-august
---

# gcloud-unrestricted-sqlserver-access: Check for Unrestricted SQL Server Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lSIHdYPNoMkIXwV4gq2A1m_zmMWeyR_dkmGVnPFTmIQFFd8PUDbrlPR0X2FVttRWYj7gsN1foYwUyuuDDwwRahlh2YW7mgnbqC1hD5RnnkEnH3RlMFEv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-unrestricted-sqlserver-access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Google Cloud VPC network firewall rules do not allow unrestricted access (0.0.0.0/0 on TCP port 1433). Restrict access to trusted IP addresses or ranges to implement the Principle of Least Privilege (POLP) and reduce the attack surface.

## PoC

```yaml
id: gcloud-unrestricted-sqlserver-access

info:
  name: Check for Unrestricted SQL Server Access
  author: princechaddha
  severity: critical
  description: |
    Ensure that Google Cloud VPC network firewall rules do not allow unrestricted access (0.0.0.0/0 on TCP port 1433). Restrict access to trusted IP addresses or ranges to implement the Principle of Least Privilege (POLP) and reduce the attack surface.
  impact: |
    Allowing unrestricted access to TCP port 1433 exposes your resources to potential brute-force or unauthorized access attacks on SQL Server.
  remediation: |
    Update your VPC firewall rules to allow SQL Server traffic only from trusted IP addresses or ranges.
  reference:
    - https://cloud.google.com/vpc/docs/firewalls
  tags: cloud,devops,gcp,gcloud,vpc,firewall,security,sqlserver,gcp-cloud-config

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

      let unrestrictedSQLRules = [];
      for (let rule of firewallRules) {
          if (
              rule.disabled === false &&
              rule.direction === "INGRESS" &&
              Array.isArray(rule.sourceRanges) && rule.sourceRanges.includes("0.0.0.0/0") &&
              Array.isArray(rule.allowed) &&
              rule.allowed.some(allowed =>
                  Array.isArray(allowed.ports) &&
                  (allowed.ports.includes("1433"))
              )
          ) {
              unrestrictedSQLRules.push(rule.name);
          }
      }

      if (unrestrictedSQLRules.length > 0) {
          Export(`The firewall rules in network ${template.networkName} of project ${template.projectId} allow unrestricted SQL Server access: ${unrestrictedSQLRules.join(", ")}`);
      }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4b0a00483046022100bb924f1b8a6c25951751348d9dbb93ae7630ff44fdd66dde03290b6f3b0e75de022100eb3fb94653b4eb69d8bb8d37906aea3b50c525fb22575b9adf9f37a15124d6ec:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-unrestricted-sqlserver-access-check-for-unrestricted-sql-server-access.yaml`](../../pocs/2025/2025_gcloud-unrestricted-sqlserver-access-check-for-unrestricted-sql-server-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-sqlserver-access.yaml
- https://trendmicro.com/cloudoneconformity/knowledge-base/gcp/CloudVPC/unrestricted-sql-server-access.html
- https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/CloudVPC/unrestricted-sql-server-access.html
- https://cve.imfht.com/poc_detail/605f54fe6307ad7ad4e3ad93db5f778387adbedf?lang=en
- https://cve.imfht.com/poc_detail/605f54fe6307ad7ad4e3ad93db5f778387adbedf
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/
- https://docs.trendmicro.com/en-us/documentation/article/trend-micro-cloud-one-main-updates-week-ending-08-august
