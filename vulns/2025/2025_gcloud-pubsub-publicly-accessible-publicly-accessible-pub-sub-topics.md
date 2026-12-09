---
title: 'gcloud-pubsub-publicly-accessible: Publicly Accessible Pub/Sub Topics'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud-pubsub-publicly-accessible
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/pubsub/gcloud-pubsub-publicly-accessible.yaml
biupoc_url: https://poc.biu.life/ti/VhjiCwvbGCcc3W-Lwe4yIzn_RtrL3q_Ids-xxxHx6XTugJ_ZTUmpQi_XjhA1raTPkxIpr1rI3nWnjblJDl9guxRKaL7R7_aOWqwBaQ
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-public-policies/ensure-gcp-pubsub-topic-is-not-anonymously-or-publicly-accessible
- https://www.binadox.com/blog/binadox-article-publicly-accessible-topics/
- https://cve.imfht.com/poc_detail/8365da497fabc5813e44560790085a6a5f0b6958
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudPubSub/gcp-pub-sub-configuration-changes-detected.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudPubSub/publicly-accessible-topics.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/gcp/pubsub_topic_is_public/
- https://stackoverflow.com/questions/38861321/public-google-cloud-pub-sub-topics
---

# gcloud-pubsub-publicly-accessible: Publicly Accessible Pub/Sub Topics

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VhjiCwvbGCcc3W-Lwe4yIzn_RtrL3q_Ids-xxxHx6XTugJ_ZTUmpQi_XjhA1raTPkxIpr1rI3nWnjblJDl9guxRKaL7R7_aOWqwBaQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-pubsub-publicly-accessible
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identify any publicly accessible Pub/Sub topics within your Google Cloud account and update their IAM policy to prevent unauthorized access and sensitive data exposure. To achieve this, remove the bindings for "allUsers" and "allAuthenticatedUsers" members from your topic's IAM policy. "allUsers" is a special member identifier representing any user on the internet, including both authenticated and unauthenticated users. Similarly, "allAuthenticatedUsers" represents any user or service account that can sign in to Google Cloud Platform (GCP) with a Google account.

## PoC

```yaml
id: gcloud-pubsub-publicly-accessible

info:
  name: Publicly Accessible Pub/Sub Topics
  author: princechaddha
  severity: high
  description: |
    Identify any publicly accessible Pub/Sub topics within your Google Cloud account and update their IAM policy to prevent unauthorized access and sensitive data exposure. To achieve this, remove the bindings for "allUsers" and "allAuthenticatedUsers" members from your topic's IAM policy. "allUsers" is a special member identifier representing any user on the internet, including both authenticated and unauthenticated users. Similarly, "allAuthenticatedUsers" represents any user or service account that can sign in to Google Cloud Platform (GCP) with a Google account.
  impact: |
    Publicly accessible Pub/Sub topics can lead to unauthorized access and data leaks, compromising sensitive information and increasing security risks.
  remediation: |
    Remove "allUsers" and "allAuthenticatedUsers" from the IAM policy bindings of your Pub/Sub topics. This ensures only authorized identities have access to the topics.
  reference:
    - https://cloud.google.com/pubsub/docs/access-control
  tags: cloud,devops,gcp,gcloud,google-cloud-pubsub,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let topic of iterate(template.pubsubTopics)){
      set("pubsubTopic", topic)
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
      gcloud pubsub topics list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: pubsubTopics
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud pubsub topics get-iam-policy $pubsubTopic --format=json | jq '.bindings[].members[]'

    matchers:
      - type: word
        words:
          - 'allUsers'
          - 'allAuthenticatedUsers'
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Publicly Accessible Pub/Sub Topic found: " + pubsubTopic + " in project: " + projectId'
# digest: 490a0046304402204083a725bc96738a4a1fb931e117c8bbfaaa3424b5337ae5485a822780d674c102204ed357c9b0b732cc5cd11dbc830f3798e7a4f3d6a73aada6c904f7629b0b1fdf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pubsub-publicly-accessible-publicly-accessible-pub-sub-topics.yaml`](../../pocs/2025/2025_gcloud-pubsub-publicly-accessible-publicly-accessible-pub-sub-topics.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/pubsub/gcloud-pubsub-publicly-accessible.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-public-policies/ensure-gcp-pubsub-topic-is-not-anonymously-or-publicly-accessible
- https://www.binadox.com/blog/binadox-article-publicly-accessible-topics/
- https://cve.imfht.com/poc_detail/8365da497fabc5813e44560790085a6a5f0b6958
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudPubSub/gcp-pub-sub-configuration-changes-detected.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudPubSub/publicly-accessible-topics.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/gcp/pubsub_topic_is_public/
- https://stackoverflow.com/questions/38861321/public-google-cloud-pub-sub-topics
