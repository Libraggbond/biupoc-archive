---
title: 'gcloud-org-service-account-creation: Service Account Creation Not Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud org service account creation
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-service-account-creation.yaml
biupoc_url: https://poc.biu.life/ti/bfHRYHyBP7lnsrtB9whwLcmxgfDoN-tWHfwKwxgeScjEQZnIbOaO8Pu0Bwg9YNqVOgJF8ST2hXN1GT4QCE7i7k_BJYPsmdXwzso7mYlO84XhEAQC
references:
- https://docs.cloud.google.com/iam/docs/troubleshoot-org-policies
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/prevent-service-account-creation.html
- https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-service-accounts
- https://support.cloudm.io/hc/en-us/articles/22017626015388-Troubleshooting-GCP-Service-Account-Key-Creation-Disabled
- https://medium.com/google-cloud/troubleshooting-101-solving-the-service-account-key-creation-is-disabled-error-9dd88c45cee4
- https://security.googlecloudcommunity.com/google-security-operations-2/service-account-key-creation-is-disabled-213
- https://www.reddit.com/r/googleworkspace/comments/1biw03d/service_account_key_creation_is_disabled/
- https://stackoverflow.com/questions/51508084/permission-denied-when-creating-a-service-account-key-using-the-gcloud-cli
---

# gcloud-org-service-account-creation: Service Account Creation Not Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bfHRYHyBP7lnsrtB9whwLcmxgfDoN-tWHfwKwxgeScjEQZnIbOaO8Pu0Bwg9YNqVOgJF8ST2hXN1GT4QCE7i7k_BJYPsmdXwzso7mYlO84XhEAQC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud org service account creation
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the creation of Cloud IAM service accounts is prevented within your Google Cloud organization through the "Disable Service Account Creation" organization policy. This allows you to easily centralize the management of your service accounts while not restricting the other permissions that your developers and administrators have on the projects within the organization.

## PoC

```yaml
id: gcloud-org-service-account-creation

info:
  name: Service Account Creation Not Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that the creation of Cloud IAM service accounts is prevented within your Google Cloud organization through the "Disable Service Account Creation" organization policy. This allows you to easily centralize the management of your service accounts while not restricting the other permissions that your developers and administrators have on the projects within the organization.
  impact: |
    By default, service accounts can be created by users based on their IAM roles and permissions. If compromised, these service accounts could be used without your knowledge to access Google Cloud resources.
  remediation: |
    Enable the "Disable Service Account Creation" policy at the organization level using the 'gcloud alpha resource-manager org-policies enable-enforce' command with the iam.disableServiceAccountCreation constraint.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/prevent-service-account-creation.html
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
      gcloud alpha resource-manager org-policies describe iam.disableServiceAccountCreation --organization=$orgId --effective --format="json(booleanPolicy)"

    matchers:
      - type: word
        words:
          - "{}"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not disabled service account creation, allowing users to create new service accounts"'
# digest: 4b0a00483046022100e04e0b4ab91889dc9566bf9458b19e335e54fc91446ea631b3ac2826ecd8f386022100c9c1a77a4f3b3f693496ed343c48a807ca2cd4c8253ba7bfdf16cf77e90197df:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-service-account-creation-service-account-creation-not-disabled.yaml`](../../pocs/2025/2025_gcloud-org-service-account-creation-service-account-creation-not-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-service-account-creation.yaml
- https://docs.cloud.google.com/iam/docs/troubleshoot-org-policies
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/prevent-service-account-creation.html
- https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-service-accounts
- https://support.cloudm.io/hc/en-us/articles/22017626015388-Troubleshooting-GCP-Service-Account-Key-Creation-Disabled
- https://medium.com/google-cloud/troubleshooting-101-solving-the-service-account-key-creation-is-disabled-error-9dd88c45cee4
- https://security.googlecloudcommunity.com/google-security-operations-2/service-account-key-creation-is-disabled-213
- https://www.reddit.com/r/googleworkspace/comments/1biw03d/service_account_key_creation_is_disabled/
- https://stackoverflow.com/questions/51508084/permission-denied-when-creating-a-service-account-key-using-the-gcloud-cli
