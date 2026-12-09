---
title: 'gcloud-iam-service-roles-project-level: Service Account Roles at Project Level'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud iam service roles project level
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-iam-service-roles-project-level.yaml
biupoc_url: https://poc.biu.life/ti/sN0DtJtLnfmDRPF3hoTzwlJ20-Stj7wBVllXvYncHfC1qDoR8tEFrqmBQBUp9ty4QGNShti0snI_fY_P6ARUQxcwbM2HEuM-gtyf8JjLjMmIGShOXM_UQTQL
references:
- https://cve.imfht.com/poc_detail/64f60fc8edc6ad846668650576fc65d798edde45?lang=en
- https://cve.imfht.com/poc_detail/64f60fc8edc6ad846668650576fc65d798edde45
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/check-for-iam-users-with-service-roles.html
- https://docs.cloud.google.com/iam/docs/service-account-permissions
- https://docs.cloud.google.com/iam/docs/roles-overview
---

# gcloud-iam-service-roles-project-level: Service Account Roles at Project Level

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sN0DtJtLnfmDRPF3hoTzwlJ20-Stj7wBVllXvYncHfC1qDoR8tEFrqmBQBUp9ty4QGNShti0snI_fY_P6ARUQxcwbM2HEuM-gtyf8JjLjMmIGShOXM_UQTQL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud iam service roles project level
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Service Account User and Service Account Token Creator roles are assigned to a user for a specific GCP service account rather than to a user at the GCP project level, in order to implement the principle of least privilege (POLP). The principle of least privilege (also known as the principle of minimal privilege) is the practice of providing every user the minimal amount of access required to perform its tasks. The Service Account User (iam.serviceAccountUser) role allows an IAM user to attach a service account to a long-running job service such as an App Engine App or Dataflow Job, whereas the Service Account Token Creator (iam.serviceAccountTokenCreator) role allows a user to directly impersonate the identity of a service account.

## PoC

```yaml
id: gcloud-iam-service-roles-project-level

info:
  name: Service Account Roles at Project Level
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Service Account User and Service Account Token Creator roles are assigned to a user for a specific GCP service account rather than to a user at the GCP project level, in order to implement the principle of least privilege (POLP). The principle of least privilege (also known as the principle of minimal privilege) is the practice of providing every user the minimal amount of access required to perform its tasks. The Service Account User (iam.serviceAccountUser) role allows an IAM user to attach a service account to a long-running job service such as an App Engine App or Dataflow Job, whereas the Service Account Token Creator (iam.serviceAccountTokenCreator) role allows a user to directly impersonate the identity of a service account.
  impact: |
    Assigning critical roles such as Service Account User and Token Creator at the project level can lead to excessive permissions that can be exploited.
  remediation: |
    Ensure these roles are assigned directly to service accounts and not at the project level to enforce the principle of least privilege.
  reference:
    - https://cloud.google.com/iam/docs/understanding-roles
  tags: cloud,devops,gcp,gcloud,google-cloud-iam,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let binding of iterate(template.bindings)){
        set("binding", binding)
        javascript(1);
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
      gcloud projects get-iam-policy $projectId --format=json

    extractors:
      - type: json
        name: bindings
        internal: true
        json:
          - '.bindings[]'

javascript:
  - code: |
        let binding = JSON.parse(template.binding);
        let projectId = template.projectId;
        if (binding.role == "roles/iam.serviceAccountUser" && binding.role == "roles/iam.serviceAccountTokenCreator"){
          Export("Service Role Misconfiguration for role " + binding.role + " for member " + binding.members + " in Project " + projectId);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4b0a00483046022100caa8c57237fa231d6653f2d83fa719f24133549a2df932fde71ec14dfa003c2b022100944cbd22c9b1be4e04f3605258b3cd1646fec559d5900fe12fc2f4ee24c2f3e0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-iam-service-roles-project-level-service-account-roles-at-project-level.yaml`](../../pocs/2025/2025_gcloud-iam-service-roles-project-level-service-account-roles-at-project-level.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-iam-service-roles-project-level.yaml
- https://cve.imfht.com/poc_detail/64f60fc8edc6ad846668650576fc65d798edde45?lang=en
- https://cve.imfht.com/poc_detail/64f60fc8edc6ad846668650576fc65d798edde45
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/check-for-iam-users-with-service-roles.html
- https://docs.cloud.google.com/iam/docs/service-account-permissions
- https://docs.cloud.google.com/iam/docs/roles-overview
