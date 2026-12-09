---
title: 'gcloud-iam-separation-duties: Enforce Separation of Duties for Service-Account Related Roles'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud iam separation duties
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-iam-separation-duties.yaml
biupoc_url: https://poc.biu.life/ti/eNGWEB20UMKt2xuSr51xk7Nmy0U0i_pAQuknAgN4ZqNyBtWAWNEZkoWywVWOwrzL4b4oa9jvJqKEAVeKFU_x9FdADnm6mi62Pp0rgqU81wUAPpAt4-J6X8FrTEz1sqaCEPa7Dg
references:
- https://www.binadox.com/blog/binadox-article-enforce-separation-of-duties-for-service-account-roles/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/enforce-separation-of-duties-for-service-account-roles.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L2.audit:03ae56b06007857e5e5093b795f2deeb
- https://hub.prowler.com/check/iam_role_sa_enforce_separation_of_duties
- https://docs.cloud.google.com/kms/docs/separation-of-duties
- https://docs.cloud.google.com/binary-authorization/docs/reference/organizational-and-iam-roles
- https://guides.spectralops.io/docs/d9_gcp_iam_18
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/google/iam/service-account-separation.md
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/gcp-iam-7/
- https://www.mindmeister.com/2825418627/gcp-config-best-practices
---

# gcloud-iam-separation-duties: Enforce Separation of Duties for Service-Account Related Roles

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eNGWEB20UMKt2xuSr51xk7Nmy0U0i_pAQuknAgN4ZqNyBtWAWNEZkoWywVWOwrzL4b4oa9jvJqKEAVeKFU_x9FdADnm6mi62Pp0rgqU81wUAPpAt4-J6X8FrTEz1sqaCEPa7Dg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud iam separation duties
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that separation of duties is enforced for all Google Cloud Platform (GCP) service-account related roles. This security principle prevents fraud and human error by dispersing the tasks and associated privileges for a specific business process among multiple users/members. Specifically, your GCP service accounts should not have the Service Account Admin and Service Account User roles assigned simultaneously.

## PoC

```yaml
id: gcloud-iam-separation-duties

info:
  name: Enforce Separation of Duties for Service-Account Related Roles
  author: princechaddha
  severity: medium
  description: |
    Ensure that separation of duties is enforced for all Google Cloud Platform (GCP) service-account related roles. This security principle prevents fraud and human error by dispersing the tasks and associated privileges for a specific business process among multiple users/members. Specifically, your GCP service accounts should not have the Service Account Admin and Service Account User roles assigned simultaneously.
  impact: |
    Failure to enforce separation of duties can lead to potential security risks including fraud and error due to excessive privileges assigned to single users.
  remediation: |
    Review and modify the roles assigned to GCP service accounts ensuring that no service account has both the Service Account Admin and Service Account User roles assigned at the same time.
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
      gcloud projects get-iam-policy $projectId --format="json"

    extractors:
      - type: json
        name: bindings
        internal: true
        json:
          - '.bindings[]'

javascript:
  - code: |
      if (template.binding && Array.isArray(template.binding.members) && template.binding.role) {
        let roles = new Set();
        template.binding.members.forEach(member => {
          roles.add(template.binding.role);
        });
        if (roles.has('roles/iam.serviceAccountAdmin') && roles.has('roles/iam.serviceAccountUser')) {
          Export("Violation of SoD: Both Service Account Admin and User roles are assigned to one or more members in Project: " + template.projectId);
        }
      }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4b0a00483046022100f96977873963d4572341b480be966bc5a739857da79d46a37e5329e0925b2ff4022100a1864f94fe2f7af79914fb819cdd6bfb5b657661bc30e13243827f9161f3ea03:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-iam-separation-duties-enforce-separation-of-duties-for-service-account-related-role.yaml`](../../pocs/2025/2025_gcloud-iam-separation-duties-enforce-separation-of-duties-for-service-account-related-role.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-iam-separation-duties.yaml
- https://www.binadox.com/blog/binadox-article-enforce-separation-of-duties-for-service-account-roles/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/enforce-separation-of-duties-for-service-account-roles.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L2.audit:03ae56b06007857e5e5093b795f2deeb
- https://hub.prowler.com/check/iam_role_sa_enforce_separation_of_duties
- https://docs.cloud.google.com/kms/docs/separation-of-duties
- https://docs.cloud.google.com/binary-authorization/docs/reference/organizational-and-iam-roles
- https://guides.spectralops.io/docs/d9_gcp_iam_18
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/google/iam/service-account-separation.md
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/gcp-iam-7/
- https://www.mindmeister.com/2825418627/gcp-config-best-practices
