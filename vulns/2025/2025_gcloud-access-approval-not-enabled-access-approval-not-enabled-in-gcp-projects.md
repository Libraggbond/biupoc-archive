---
title: 'gcloud-access-approval-not-enabled: Access Approval Not Enabled in GCP Projects'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-access-approval-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/jzPCN-I8tc2vW8LAOnfipzpbkWf1ajihX4SnqqTukkVWKzwUaV79BBQFY7TSuPz5vSqD11FzGio0YTka5FLrHswv4haXXpF5RrlTp15Q7Fle6r4AiWhBXvPK
references:
- https://docs.cloud.google.com/assured-workloads/access-approval/docs/overview
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_Foundation_v4.0.0_L2.audit:fa52d368d6a6f6384c164024695cfd29
- https://support.icompaas.com/support/solutions/articles/62000233003-2-15-ensure-access-approval-is-enabled-automated-
- https://gsl.dome9.com/D9.GCP.IAM.61.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/enable-access-approval.html
- https://docs.datadoghq.com/security/default_rules/def-000-cyd/
- https://www.devopsschool.com/tutorials/google-cloud-access-approval-tutorial-architecture-pricing-use-cases-and-hands-on-guide-for-access-and-resource-management/
- https://pypi.org/project/google-cloud-access-approval/
---

# gcloud-access-approval-not-enabled: Access Approval Not Enabled in GCP Projects

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jzPCN-I8tc2vW8LAOnfipzpbkWf1ajihX4SnqqTukkVWKzwUaV79BBQFY7TSuPz5vSqD11FzGio0YTka5FLrHswv4haXXpF5RrlTp15Q7Fle6r4AiWhBXvPK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Access Approval is enabled within your Google Cloud Platform (GCP) account to allow your explicit approval whenever Google personnel need to access your GCP projects. Once enabled, you can delegate users within your organization to approve access requests through IAM. Requests will show the requester's name/ID via email or Pub/Sub message for approval.

## PoC

```yaml
id: gcloud-access-approval-not-enabled

info:
  name: Access Approval Not Enabled in GCP Projects
  author: princechaddha
  severity: high
  description: |
    Ensure that Access Approval is enabled within your Google Cloud Platform (GCP) account to allow your explicit approval whenever Google personnel need to access your GCP projects. Once enabled, you can delegate users within your organization to approve access requests through IAM. Requests will show the requester's name/ID via email or Pub/Sub message for approval.
  impact: |
    If Access Approval is not enabled, unauthorized access by Google personnel may occur without your knowledge, leading to potential security risks and data breaches.
  remediation: |
    Enable Access Approval in your GCP projects to create a new control and logging layer that reveals who in your organization approved or denied access requests.
  reference:
    - https://cloud.google.com/access-approval/docs/quickstart
  tags: cloud,devops,gcp,gcloud,google-cloud-platform,gcp-cloud-config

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
      gcloud access-approval settings get --project $projectId --format="json(enrolledServices)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Access Approval not enabled in Project: " + projectId'
# digest: 4b0a0048304602210090096c58b936c5d0b3cdc8ddfe448f87c8813c9a16ea0f2307ab29e0b1627b11022100ebaf5d8d37861aa286f40720b9681596e0cf50ac847b020012a559e676e8b384:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-access-approval-not-enabled-access-approval-not-enabled-in-gcp-projects.yaml`](../../pocs/2025/2025_gcloud-access-approval-not-enabled-access-approval-not-enabled-in-gcp-projects.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-access-approval-not-enabled.yaml
- https://docs.cloud.google.com/assured-workloads/access-approval/docs/overview
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_Foundation_v4.0.0_L2.audit:fa52d368d6a6f6384c164024695cfd29
- https://support.icompaas.com/support/solutions/articles/62000233003-2-15-ensure-access-approval-is-enabled-automated-
- https://gsl.dome9.com/D9.GCP.IAM.61.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/enable-access-approval.html
- https://docs.datadoghq.com/security/default_rules/def-000-cyd/
- https://www.devopsschool.com/tutorials/google-cloud-access-approval-tutorial-architecture-pricing-use-cases-and-hands-on-guide-for-access-and-resource-management/
- https://pypi.org/project/google-cloud-access-approval/
