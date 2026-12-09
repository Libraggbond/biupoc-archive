---
title: 'gcloud-pubsub-crossproject-access: Pub/Sub Subscription Cross-Project Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud pubsub
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/pubsub/gcloud-pubsub-crossproject-access.yaml
biupoc_url: https://poc.biu.life/ti/vTKQxGREzck7jGWcd4tB9W973kkFh9s2Ca846mBcGu0dQ7ZSFtYbyvLoowTfBT8X4pUEd8CRhsGxuMcdA5jPlcwKCZduJ_-Bm9uKIaCxFTBMaMBc0utUnYQ
references:
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-cross-project-pubsub-messaging-with-iam-permissions/view
- https://stackoverflow.com/questions/62496797/setting-up-pub-sub-subscription-across-different-project
- https://docs.cloud.google.com/pubsub/docs/access-control
- https://cloud.google.com/blog/topics/developers-practitioners/cross-region-and-cross-project-event-routing-eventarc-and-pubsub
- https://www.binadox.com/blog/binadox-article-topic-cross-project-access/
- https://docs.cloud.google.com/pubsub/docs/create-subscription
- https://oneuptime.com/blog/post/2026-02-02-pubsub-iam/view
- https://docs.cloud.google.com/eventarc/docs/cross-project-triggers
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/
---

# gcloud-pubsub-crossproject-access: Pub/Sub Subscription Cross-Project Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vTKQxGREzck7jGWcd4tB9W973kkFh9s2Ca846mBcGu0dQ7ZSFtYbyvLoowTfBT8X4pUEd8CRhsGxuMcdA5jPlcwKCZduJ_-Bm9uKIaCxFTBMaMBc0utUnYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud pubsub
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Pub/Sub subscriptions are configured to allow access only to trusted GCP projects to protect against unauthorized cross-project access. The list with the trusted GCP projects must be defined in the conformity rule settings, in the Trend Cloud One™ – Conformity account console.

## PoC

```yaml
id: gcloud-pubsub-crossproject-access

info:
  name: Pub/Sub Subscription Cross-Project Access
  author: princechaddha
  severity: high
  description: |
    Ensure that your Google Cloud Pub/Sub subscriptions are configured to allow access only to trusted GCP projects to protect against unauthorized cross-project access. The list with the trusted GCP projects must be defined in the conformity rule settings, in the Trend Cloud One™ – Conformity account console.
  impact: |
    Allowing access to Pub/Sub subscriptions from untrusted GCP projects can lead to unauthorized data access, privilege escalation, and potential data exfiltration.
  remediation: |
    Restrict access to Pub/Sub subscriptions by configuring IAM policies to include only trusted service accounts or users. Ensure roles such as "roles/pubsub.subscriber", "roles/pubsub.editor", or "roles/pubsub.admin" are only assigned to trusted principals.
  reference:
    - https://cloud.google.com/pubsub/docs/access-control
    - https://cloudone.trendmicro.com/docs/conformity
  tags: cloud,devops,gcp,gcloud,google-cloud-pubsub,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let pubsubSubscription of iterate(template.subscriptions)){
      set("subscriptionName", pubsubSubscription)
      code(3)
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
      gcloud pubsub subscriptions list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: subscriptions
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud pubsub subscriptions get-iam-policy $subscriptionName --format=json | jq '.bindings[]'

    matchers:
      - type: word
        words:
          - '@'

    extractors:
      - type: dsl
        dsl:
          - '"Pub/Sub subscription " + subscriptionName + " in project " + projectId + " has cross-project access configured with one or more untrusted members."'
# digest: 4a0a00473045022100cf5daef669d70a8709759d4df7a2cf30496f9f83e0c47c4c04ff56351037ef40022057077361e1e73dd4aed5ca8f9a26a61abb15729f1b6b7df3394b5df852cdf74e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pubsub-crossproject-access-pub-sub-subscription-cross-project-access.yaml`](../../pocs/2025/2025_gcloud-pubsub-crossproject-access-pub-sub-subscription-cross-project-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/pubsub/gcloud-pubsub-crossproject-access.yaml
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-cross-project-pubsub-messaging-with-iam-permissions/view
- https://stackoverflow.com/questions/62496797/setting-up-pub-sub-subscription-across-different-project
- https://docs.cloud.google.com/pubsub/docs/access-control
- https://cloud.google.com/blog/topics/developers-practitioners/cross-region-and-cross-project-event-routing-eventarc-and-pubsub
- https://www.binadox.com/blog/binadox-article-topic-cross-project-access/
- https://docs.cloud.google.com/pubsub/docs/create-subscription
- https://oneuptime.com/blog/post/2026-02-02-pubsub-iam/view
- https://docs.cloud.google.com/eventarc/docs/cross-project-triggers
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/
