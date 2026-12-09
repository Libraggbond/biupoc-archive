---
title: 'gcloud-service-account-admin-restriction: Restrict Administrator Access for Service Accounts'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-service-account-admin-restriction
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-service-account-admin-restriction.yaml
biupoc_url: https://poc.biu.life/ti/pEDqis-7XUcK9CLKoYDpDMJo-nlvVKiyMAAcblhKEMwD-OJdoAKzEJCa1ZDwsQsLN-YD3GkOqyF1QlsOz3OND-MmT1T7mH7ljf8bQrpnBjl1CYrS916eYWO0vRk5qJbWUg
references:
- https://www.binadox.com/blog/binadox-article-restrict-admin-access-for-service-accounts/
- https://docs.cloud.google.com/iam/docs/manage-access-service-accounts
- https://docs.cloud.google.com/organization-policy/restrict-service-accounts
- https://support.kawach.ai/checks/gcp/general/restrict-admin-roles-service-accounts/
- https://www.cloudanix.com/blog/implementing-iam-in-the-google-cloud-platform-gcp
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/
- https://orca.security/resources/blog/service-account-with-administrative-privileges-within-project-scope/
- https://www.sans.org/blog/mitigating-risk-default-service-accounts-google-cloud
- https://support.icompaas.com/support/solutions/articles/62000232881-1-5-ensure-service-accounts-do-not-have-admin-privileges-automated-
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-iam-policies/bc-gcp-iam-4
---

# gcloud-service-account-admin-restriction: Restrict Administrator Access for Service Accounts

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pEDqis-7XUcK9CLKoYDpDMJo-nlvVKiyMAAcblhKEMwD-OJdoAKzEJCa1ZDwsQsLN-YD3GkOqyF1QlsOz3OND-MmT1T7mH7ljf8bQrpnBjl1CYrS916eYWO0vRk5qJbWUg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-service-account-admin-restriction
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud user-managed service accounts are not using privileged (administrator) roles, in order to implement the principle of least privilege and prevent any accidental or intentional modifications that may lead to data leaks and/or data loss. A user-managed service account is an identity that a virtual machine (VM) instance or an application can use to run API requests on your behalf. GCP service accounts can create, modify, or delete resources only if you grant the necessary IAM permissions, at the project or resource level.

## PoC

```yaml
id: gcloud-service-account-admin-restriction

info:
  name: Restrict Administrator Access for Service Accounts
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Cloud user-managed service accounts are not using privileged (administrator) roles, in order to implement the principle of least privilege and prevent any accidental or intentional modifications that may lead to data leaks and/or data loss. A user-managed service account is an identity that a virtual machine (VM) instance or an application can use to run API requests on your behalf. GCP service accounts can create, modify, or delete resources only if you grant the necessary IAM permissions, at the project or resource level.
  impact: |
    Using service accounts with administrative privileges can lead to potential over-privileged scenarios, increasing the risk of security breaches and unauthorized access.
  remediation: |
    Review and minimize the roles assigned to service accounts, ensuring no administrative privileges are granted unless absolutely necessary.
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
        let isAdminRole = ["roles/editor", "roles/owner"].includes(binding.role) || /admin/i.test(binding.role);
        let projectId = template.projectId;
        if (isAdminRole) {
          Export("Service Account with Admin Privileges " + binding.members.join(", ") + " in project " + projectId);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4b0a00483046022100bfc245889da67838def2368e3e06788c9285c886515c9d34d515b83781cf3f72022100d26ed6c27389bcb8450fb7d84e98ee490b9d084a29d8e3e5bce619f8fe2a7375:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-service-account-admin-restriction-restrict-administrator-access-for-service-account.yaml`](../../pocs/2025/2025_gcloud-service-account-admin-restriction-restrict-administrator-access-for-service-account.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-service-account-admin-restriction.yaml
- https://www.binadox.com/blog/binadox-article-restrict-admin-access-for-service-accounts/
- https://docs.cloud.google.com/iam/docs/manage-access-service-accounts
- https://docs.cloud.google.com/organization-policy/restrict-service-accounts
- https://support.kawach.ai/checks/gcp/general/restrict-admin-roles-service-accounts/
- https://www.cloudanix.com/blog/implementing-iam-in-the-google-cloud-platform-gcp
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/
- https://orca.security/resources/blog/service-account-with-administrative-privileges-within-project-scope/
- https://www.sans.org/blog/mitigating-risk-default-service-accounts-google-cloud
- https://support.icompaas.com/support/solutions/articles/62000232881-1-5-ensure-service-accounts-do-not-have-admin-privileges-automated-
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-iam-policies/bc-gcp-iam-4
