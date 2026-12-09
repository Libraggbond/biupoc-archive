---
title: 'gcloud-iam-admin-roles: IAM Users with Administrative Roles'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud iam admin roles
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-iam-admin-roles.yaml
biupoc_url: https://poc.biu.life/ti/u5vFQNE5gyrq4-oqE5kP3Gb_l47ErrZNq_aFvIqeRNeA-nGuz-g3Xgh2QpdCON93RBFOFqfzQh0RIUYwjQt7q4gknNyHcWPCFH4PXiXw7Q
references:
- https://projectdiscovery.io/blog/gcp-cloud-configuration-review-templates-nuclei-templates-v10-2-0
- https://cve.imfht.com/poc_detail/8a18cc3ee262edf691022f15c2522c7e542007e6
---

# gcloud-iam-admin-roles: IAM Users with Administrative Roles

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u5vFQNE5gyrq4-oqE5kP3Gb_l47ErrZNq_aFvIqeRNeA-nGuz-g3Xgh2QpdCON93RBFOFqfzQh0RIUYwjQt7q4gknNyHcWPCFH4PXiXw7Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud iam admin roles
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that IAM roles with privileged administrative permissions are not assigned to IAM identities (users, groups, and service accounts) to promote least privilege and provide your members (principals) the minimal access required to perform their tasks. When IAM members have administrator privileges (Owner and Editor roles, or roles containing "Admin" or "admin" in their names), they can access, create, and manage cloud resources.

## PoC

```yaml
id: gcloud-iam-admin-roles

info:
  name: IAM Users with Administrative Roles
  author: princechaddha
  severity: medium
  description: |
    Ensure that IAM roles with privileged administrative permissions are not assigned to IAM identities (users, groups, and service accounts) to promote least privilege and provide your members (principals) the minimal access required to perform their tasks. When IAM members have administrator privileges (Owner and Editor roles, or roles containing "Admin" or "admin" in their names), they can access, create, and manage cloud resources.
  impact: |
    Administrative roles grant excessive permissions that violate the principle of least privilege, potentially allowing users to perform unauthorized or accidental changes across resources.
  remediation: |
    Remove administrative roles (Owner, Editor, and roles containing "Admin" or "admin") from IAM members and replace them with more granular roles that follow the principle of least privilege.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/IAM/roles-with-admin-permissions.html
    - https://cloud.google.com/iam/docs/understanding-roles
  tags: cloud,devops,gcp,gcloud,iam,security,admin,permissions,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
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
      gcloud projects get-iam-policy $projectId --format="json(bindings[?(@.role=='roles/owner' || @.role=='roles/editor' || @.role contains 'admin' || @.role contains 'Admin')])"

    matchers:
      - type: word
        words:
          - '"role":'

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has IAM users with administrative roles that grant excessive permissions"'
# digest: 490a00463044022014266e9a674d6e36a5b28ee3a9d6582b0a4675548705931e71c3b34e8ec0cd9002204027a74caf1b478c1e623efacdacf7fad285f454c89fa0d178c440e91680c379:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-iam-admin-roles-iam-users-with-administrative-roles.yaml`](../../pocs/2025/2025_gcloud-iam-admin-roles-iam-users-with-administrative-roles.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-iam-admin-roles.yaml
- https://projectdiscovery.io/blog/gcp-cloud-configuration-review-templates-nuclei-templates-v10-2-0
- https://cve.imfht.com/poc_detail/8a18cc3ee262edf691022f15c2522c7e542007e6
