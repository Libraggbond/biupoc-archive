---
title: 'gcloud-org-auto-iam-grants: Automatic IAM Role Grants for Default Service Accounts Not Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud org auto iam grants
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-auto-iam-grants.yaml
biupoc_url: https://poc.biu.life/ti/SWpOS3TKZW6MREtt7SgASs1YQwVfj4S-SPT-vWErp2P7_G2OtJiNWw7Fp67CIE1XgCRL8hNua48kLcNjZLylTA34wUv5TaMjFsSndBa9p9MPtM7zSwX6oDqFV78I9vXzfEskT20lXDrCFXxY
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/disable-automatic-role-grants.html
- https://docs.cloud.google.com/organization-policy/restrict-service-accounts
- https://www.binadox.com/blog/binadox-article-disable-automatic-role-grants/
- https://gsl.dome9.com/D9.GCP.IAM.60.html
- https://cloud.google.com/blog/products/identity-security/introducing-stronger-default-org-policies-for-our-customers
- https://hub.guardrails.turbot.com/mods/gcp/policies/gcp-orgpolicy/iamAutomaticIamGrantsForDefaultServiceAccounts
- https://securitylabs.datadoghq.com/articles/google-cloud-default-service-accounts/
- https://orca.security/resources/blog/vm-instance-using-the-default-service-account/
---

# gcloud-org-auto-iam-grants: Automatic IAM Role Grants for Default Service Accounts Not Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SWpOS3TKZW6MREtt7SgASs1YQwVfj4S-SPT-vWErp2P7_G2OtJiNWw7Fp67CIE1XgCRL8hNua48kLcNjZLylTA34wUv5TaMjFsSndBa9p9MPtM7zSwX6oDqFV78I9vXzfEskT20lXDrCFXxY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud org auto iam grants
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "Disable Automatic IAM Grants for Default Service Accounts" policy is enforced for your Google Cloud Platform (GCP) organizations and projects in order to deactivate the automatic IAM role grant for default service accounts. When a default service account is created, it is automatically granted the Editor role ("roles/editor") on your project.

## PoC

```yaml
id: gcloud-org-auto-iam-grants

info:
  name: Automatic IAM Role Grants for Default Service Accounts Not Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that "Disable Automatic IAM Grants for Default Service Accounts" policy is enforced for your Google Cloud Platform (GCP) organizations and projects in order to deactivate the automatic IAM role grant for default service accounts. When a default service account is created, it is automatically granted the Editor role ("roles/editor") on your project.
  impact: |
    When automatic IAM grants are enabled, default service accounts automatically receive Editor role permissions, which violates the principle of least privilege and increases security risks.
  remediation: |
    Enable the "Disable Automatic IAM Grants for Default Service Accounts" policy at the organization level using the 'gcloud alpha resource-manager org-policies enable-enforce' command or through the Google Cloud Console.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/disable-automatic-role-grants.html
    - https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,iam,organization,gcp-cloud-config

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
      gcloud alpha resource-manager org-policies describe iam.automaticIamGrantsForDefaultServiceAccounts --organization=$orgId --effective --format="json(booleanPolicy)"

    matchers:
      - type: word
        words:
          - "{}"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not disabled automatic IAM role grants for default service accounts"'
# digest: 4a0a00473045022100bf86a20af78d15632ac4b348caacbc62594b6f1e9e8e5065cf7650abd402f447022030a248868002fc3912ea6eb493de37c6576f533cd21112a58924f6065241a31f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-auto-iam-grants-automatic-iam-role-grants-for-default-service-accounts-not-disa.yaml`](../../pocs/2025/2025_gcloud-org-auto-iam-grants-automatic-iam-role-grants-for-default-service-accounts-not-disa.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-auto-iam-grants.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/disable-automatic-role-grants.html
- https://docs.cloud.google.com/organization-policy/restrict-service-accounts
- https://www.binadox.com/blog/binadox-article-disable-automatic-role-grants/
- https://gsl.dome9.com/D9.GCP.IAM.60.html
- https://cloud.google.com/blog/products/identity-security/introducing-stronger-default-org-policies-for-our-customers
- https://hub.guardrails.turbot.com/mods/gcp/policies/gcp-orgpolicy/iamAutomaticIamGrantsForDefaultServiceAccounts
- https://securitylabs.datadoghq.com/articles/google-cloud-default-service-accounts/
- https://orca.security/resources/blog/vm-instance-using-the-default-service-account/
