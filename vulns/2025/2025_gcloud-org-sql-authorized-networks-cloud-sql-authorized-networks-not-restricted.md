---
title: 'gcloud-org-sql-authorized-networks: Cloud SQL Authorized Networks Not Restricted'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud org sql authorized networks
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-sql-authorized-networks.yaml
biupoc_url: https://poc.biu.life/ti/gdFX6-pY6X29Jdewf6zqAa0aDcD5QpVmAzExXos1KLVSeG2PKfR7O0CwAoomZOaUVHuUFsySEmXTmeyih6QOLPoG85ZFOA8ram6FIj8GS-G0K9D71UVTR-c
references:
- https://docs.cloud.google.com/sql/docs/mysql/org-policy/org-policy
- https://docs.cloud.google.com/sql/docs/mysql/authorize-networks
- https://kloudle.com/academy/how-to-restrict-access-to-public-cloud-sql-database-instances/
- https://medium.com/google-cloud/why-cant-i-connect-to-cloud-sql-demystifying-networking-for-your-database-44075c61d6e9
- https://dev.to/3sne/understanding-cloud-sql-connections-1p58
- https://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
---

# gcloud-org-sql-authorized-networks: Cloud SQL Authorized Networks Not Restricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gdFX6-pY6X29Jdewf6zqAa0aDcD5QpVmAzExXos1KLVSeG2PKfR7O0CwAoomZOaUVHuUFsySEmXTmeyih6QOLPoG85ZFOA8ram6FIj8GS-G0K9D71UVTR-c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud org sql authorized networks
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "Restrict Authorized Networks on Cloud SQL instances" policy is enforced for your Google Cloud Platform (GCP) organization to deny IAM members to add authorized networks in order to provide access to your security-critical SQL database instances. By default, authorized networks can be added to any Cloud SQL database instance.

## PoC

```yaml
id: gcloud-org-sql-authorized-networks

info:
  name: Cloud SQL Authorized Networks Not Restricted
  author: princechaddha
  severity: medium
  description: |
    Ensure that "Restrict Authorized Networks on Cloud SQL instances" policy is enforced for your Google Cloud Platform (GCP) organization to deny IAM members to add authorized networks in order to provide access to your security-critical SQL database instances. By default, authorized networks can be added to any Cloud SQL database instance.
  impact: |
    Without restricting authorized networks, Cloud SQL instances can be configured to allow access from any IP address, potentially exposing databases to unauthorized access from the internet.
  remediation: |
    Enable the "Restrict Authorized Networks on Cloud SQL instances" policy at the organization level using the 'gcloud alpha resource-manager org-policies enable-enforce' command with the sql.restrictAuthorizedNetworks constraint.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/restrict-authorized-networks.html
    - https://cloud.google.com/sql/docs/mysql/authorize-networks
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
      gcloud alpha resource-manager org-policies describe sql.restrictAuthorizedNetworks --organization=$orgId --effective --format="json(booleanPolicy)"

    matchers:
      - type: word
        words:
          - "{}"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not restricted authorized networks for Cloud SQL instances, allowing potential public access"'
# digest: 4a0a00473045022100803f05ecf3abaa8d0e458937c01e133537c7d3a941acd349df98bdbf774e695502206d5bc20b1b5953e4c513e6412ddd8fc77f5ba78e3c7b1e0f94326cd40273c662:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-sql-authorized-networks-cloud-sql-authorized-networks-not-restricted.yaml`](../../pocs/2025/2025_gcloud-org-sql-authorized-networks-cloud-sql-authorized-networks-not-restricted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-sql-authorized-networks.yaml
- https://docs.cloud.google.com/sql/docs/mysql/org-policy/org-policy
- https://docs.cloud.google.com/sql/docs/mysql/authorize-networks
- https://kloudle.com/academy/how-to-restrict-access-to-public-cloud-sql-database-instances/
- https://medium.com/google-cloud/why-cant-i-connect-to-cloud-sql-demystifying-networking-for-your-database-44075c61d6e9
- https://dev.to/3sne/understanding-cloud-sql-connections-1p58
- https://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
