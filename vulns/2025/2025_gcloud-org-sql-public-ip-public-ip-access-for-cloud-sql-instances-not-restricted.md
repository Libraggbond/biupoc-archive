---
title: 'gcloud-org-sql-public-ip: Public IP Access for Cloud SQL Instances Not Restricted'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-org-sql-public-ip
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-sql-public-ip.yaml
biupoc_url: https://poc.biu.life/ti/yS3Ec8WSgprQb-gLffxJAaGtv-gl4mhDwFOg8T-1I3nw2VDpfuKrohCDIXlvYsIcXCF_E1WhxgMEhKmYwLWKs2o_8M6HKKFAX18ZyvwN2aNVrQNLdHhuFmWkbdSI6d_cUCg
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/restrict-public-ip-access-at-organization-level.html
- https://docs.cloud.google.com/sql/docs/mysql/org-policy/org-policy
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-11
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L2.audit:32f054ac9c891ce8628fd93da9f873e7
- https://www.binadox.com/blog/binadox-article-restrict-public-ip-access-at-organization-level/
- https://cloud.google.com/sql/docs/mysql/configure-ip
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/cloudsql-instance-publicly-accessible/
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/13018474480
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
---

# gcloud-org-sql-public-ip: Public IP Access for Cloud SQL Instances Not Restricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yS3Ec8WSgprQb-gLffxJAaGtv-gl4mhDwFOg8T-1I3nw2VDpfuKrohCDIXlvYsIcXCF_E1WhxgMEhKmYwLWKs2o_8M6HKKFAX18ZyvwN2aNVrQNLdHhuFmWkbdSI6d_cUCg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-org-sql-public-ip
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "Restrict Public IP access on Cloud SQL instances" policy is enforced for your Google Cloud organizations. Due to strict security and compliance regulations, you can't allow GCP members to configure security-critical database instances with public IPs. For highly sensitive workloads, the access to the SQL database instances can be made only through private IP addresses or Google Cloud SQL Proxy.

## PoC

```yaml
id: gcloud-org-sql-public-ip

info:
  name: Public IP Access for Cloud SQL Instances Not Restricted
  author: princechaddha
  severity: medium
  description: |
    Ensure that "Restrict Public IP access on Cloud SQL instances" policy is enforced for your Google Cloud organizations. Due to strict security and compliance regulations, you can't allow GCP members to configure security-critical database instances with public IPs. For highly sensitive workloads, the access to the SQL database instances can be made only through private IP addresses or Google Cloud SQL Proxy.
  impact: |
    Without restricting public IP access, Cloud SQL instances can be configured with public IP addresses, potentially exposing sensitive databases to unauthorized access from the internet.
  remediation: |
    Enable the "Restrict Public IP access on Cloud SQL instances" policy at the organization level using the 'gcloud alpha resource-manager org-policies enable-enforce' command with the sql.restrictPublicIp constraint.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/restrict-public-ip-access-at-organization-level.html
    - https://cloud.google.com/sql/docs/mysql/configure-ip
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,sql,networking,gcp-cloud-config

flow: |
  code(1)
  for(let orgId of iterate(template.orgIds)){
    set("orgId", orgId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud organizations list --format="json(name)"

    extractors:
      - type: json
        name: orgIds
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud alpha resource-manager org-policies describe sql.restrictPublicIp --organization=$orgId --effective --format="json(booleanPolicy)"

    matchers:
      - type: word
        words:
          - "{}"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not restricted public IP access for Cloud SQL instances, allowing databases to be exposed to the internet"'
# digest: 4a0a00473045022100e31b9dc72c70e436527c709a13375971850e241a9e7fd28f42d639c75e0e122c02206969dd47000b1b8a3aaeb844818ebec000e013aa7ef98b5aa42bc8df94c24b72:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-sql-public-ip-public-ip-access-for-cloud-sql-instances-not-restricted.yaml`](../../pocs/2025/2025_gcloud-org-sql-public-ip-public-ip-access-for-cloud-sql-instances-not-restricted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-sql-public-ip.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/restrict-public-ip-access-at-organization-level.html
- https://docs.cloud.google.com/sql/docs/mysql/org-policy/org-policy
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-11
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L2.audit:32f054ac9c891ce8628fd93da9f873e7
- https://www.binadox.com/blog/binadox-article-restrict-public-ip-access-at-organization-level/
- https://cloud.google.com/sql/docs/mysql/configure-ip
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/cloudsql-instance-publicly-accessible/
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/13018474480
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
