---
title: 'gcloud-org-service-account-key-upload: Service Account Key Upload Not Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-org-service-account-key-upload
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-service-account-key-upload.yaml
biupoc_url: https://poc.biu.life/ti/w2_2OhHokJftxZSXfC8GGa1j0wODemf4xfBpRQ_tfKZI7JlekYR3fXGq_Oajh55Y6-LKJj4aoG1UdJQey1PfwprGJahyeSJhMwR8q2ADGoDZsIZlfx_9Bv4z
references:
- https://docs.cloud.google.com/iam/docs/keys-upload
- https://cloudanix.com/docs/gcp/audit/gcpiamcompliance/rules/disable_service_account_key_upload
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-service-account-key-creation.yaml
- https://docs.cloud.google.com/iam/docs/keys-disable-enable
- https://support.cloudm.io/hc/en-us/articles/22017626015388-Troubleshooting-GCP-Service-Account-Key-Creation-Disabled
- https://dev.to/tahsin000/fixing-service-account-key-creation-is-disabled-in-google-cloud-3190
- https://oneuptime.com/blog/post/2026-02-17-how-to-enforce-service-account-key-creation-restrictions-with-organization-policies/view
- https://cloud.google.com/resource-manager/docs/organization-policy/restricting-service-accounts
---

# gcloud-org-service-account-key-upload: Service Account Key Upload Not Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w2_2OhHokJftxZSXfC8GGa1j0wODemf4xfBpRQ_tfKZI7JlekYR3fXGq_Oajh55Y6-LKJj4aoG1UdJQey1PfwprGJahyeSJhMwR8q2ADGoDZsIZlfx_9Bv4z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-org-service-account-key-upload
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that user-managed service account key upload is disabled within your Google Cloud project, folder, or the entire organization, through the "Disable Service Account Key Upload" organization policy. This allows you to control the upload process of unmanaged long-term credentials for your Cloud IAM service accounts. By default, users can upload keys to service accounts based on their Cloud IAM roles and permissions.

## PoC

```yaml
id: gcloud-org-service-account-key-upload

info:
  name: Service Account Key Upload Not Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that user-managed service account key upload is disabled within your Google Cloud project, folder, or the entire organization, through the "Disable Service Account Key Upload" organization policy. This allows you to control the upload process of unmanaged long-term credentials for your Cloud IAM service accounts. By default, users can upload keys to service accounts based on their Cloud IAM roles and permissions.
  impact: |
    User-managed keys are extremely powerful credentials and they can pose a security risk if not managed correctly. If compromised, anyone with these credentials can access GCP resources through the associated service account.
  remediation: |
    Enable the "Disable Service Account Key Upload" policy at the organization level using the 'gcloud alpha resource-manager org-policies enable-enforce' command with the iam.disableServiceAccountKeyUpload constraint.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/disable-service-account-key-upload.html
    - https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,iam,service-account,gcp-cloud-config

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
      gcloud alpha resource-manager org-policies describe iam.disableServiceAccountKeyUpload --organization=$orgId --effective --format="json(booleanPolicy)"

    matchers:
      - type: word
        words:
          - "{}"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not disabled service account key upload, allowing users to upload unmanaged keys"'
# digest: 4a0a004730450220466125403fe640c356d99f8bbabbf2fe9bb980180876f87368ca00409c083f1a022100800670e74ee332bed168dcb2c15519dfbbbe3578b1ce4d66285a8a2db4ed1166:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-service-account-key-upload-service-account-key-upload-not-disabled.yaml`](../../pocs/2025/2025_gcloud-org-service-account-key-upload-service-account-key-upload-not-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-service-account-key-upload.yaml
- https://docs.cloud.google.com/iam/docs/keys-upload
- https://cloudanix.com/docs/gcp/audit/gcpiamcompliance/rules/disable_service_account_key_upload
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-service-account-key-creation.yaml
- https://docs.cloud.google.com/iam/docs/keys-disable-enable
- https://support.cloudm.io/hc/en-us/articles/22017626015388-Troubleshooting-GCP-Service-Account-Key-Creation-Disabled
- https://dev.to/tahsin000/fixing-service-account-key-creation-is-disabled-in-google-cloud-3190
- https://oneuptime.com/blog/post/2026-02-17-how-to-enforce-service-account-key-creation-restrictions-with-organization-policies/view
- https://cloud.google.com/resource-manager/docs/organization-policy/restricting-service-accounts
