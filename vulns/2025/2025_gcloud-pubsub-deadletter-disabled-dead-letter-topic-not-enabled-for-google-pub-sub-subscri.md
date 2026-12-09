---
title: 'gcloud-pubsub-deadletter-disabled: Dead Letter Topic Not Enabled for Google Pub/Sub Subscriptions'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcloud pubsub
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/pubsub/gcloud-pubsub-deadletter-disabled.yaml
biupoc_url: https://poc.biu.life/ti/UTuhpk2fEw_bG3bjDPFsG8Z6mR15vhyLHYiogjF-3B_g_ESv6gDAQkyR6M1r9R19kCP0ijq8BvXCvlPKcFwGqv-VBcT6piESXGHyMcTpBA0DAO-Xe-Fh9PYozsul0vjH62IUvXbqvgVtPcJ9
references:
- https://cloud-kb.sentinelone.com/pub/sub-subscriptions-dead-lettering-disabled
- https://docs.cloud.google.com/pubsub/docs/dead-letter-topics
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/googleapis/google-cloud-go/issues/1977
- https://stackoverflow.com/questions/61809319/google-cloud-functions-cant-use-pub-sub-dead-letter-topic
- https://discuss.google.dev/t/deadlettering-is-not-working/122843
- https://oneuptime.com/blog/post/2026-01-26-pubsub-dead-letter-topics/view
- https://cloud.google.com/pubsub/docs/dead-letter-topics
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-dead-letter-topics-in-pubsub-for-failed-message-handling/view
- https://drdroid.io/stack-diagnosis/google-pub-sub-dead-letter-topic-not-found-error-encountered-when-using-google-pub-sub
---

# gcloud-pubsub-deadletter-disabled: Dead Letter Topic Not Enabled for Google Pub/Sub Subscriptions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UTuhpk2fEw_bG3bjDPFsG8Z6mR15vhyLHYiogjF-3B_g_ESv6gDAQkyR6M1r9R19kCP0ijq8BvXCvlPKcFwGqv-VBcT6piESXGHyMcTpBA0DAO-Xe-Fh9PYozsul0vjH62IUvXbqvgVtPcJ9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcloud pubsub
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that each Google Cloud Pub/Sub subscription is configured to use a dead-letter topic (DLQ) to capture undeliverable messages. Pub/Sub subscriptions allow for a maximum number of delivery attempts. Messages that cannot be delivered after the maximum attempts are sent to the dead-letter topic, ensuring they can be reviewed and handled appropriately.

## PoC

```yaml
id: gcloud-pubsub-deadletter-disabled

info:
  name: Dead Letter Topic Not Enabled for Google Pub/Sub Subscriptions
  author: princechaddha
  severity: low
  description: |
    Ensure that each Google Cloud Pub/Sub subscription is configured to use a dead-letter topic (DLQ) to capture undeliverable messages. Pub/Sub subscriptions allow for a maximum number of delivery attempts. Messages that cannot be delivered after the maximum attempts are sent to the dead-letter topic, ensuring they can be reviewed and handled appropriately.
  impact: |
    Subscriptions without a dead-letter topic may result in loss of undeliverable messages, leading to potential data loss and reduced message reliability.
  remediation: |
    Configure a dead-letter topic for all Google Cloud Pub/Sub subscriptions to capture undeliverable messages. This ensures messages can be retained and addressed later.
  reference:
    - https://cloud.google.com/pubsub/docs/dead-letter-topics
  tags: cloud,devops,gcp,gcloud,google-cloud-pubsub,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let topicName of iterate(template.topics)){
      set("pubsubTopic", topicName)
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
        name: topics
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud pubsub subscriptions describe $pubsubTopic --format="json(deadLetterPolicy.deadLetterTopic)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Dead Letter Topic not enabled for Pub/Sub subscription: " + pubsubTopic + " in project: " + projectId'
# digest: 4a0a0047304502210098038925cd3847e3e8f6f2c1e5a49b25585689a0a1fe8d36ff5f6bc7f2746c0502207341e7dd48090f3b14d8d588dff00e049fabd22d1a65208d7990eefd6849d580:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pubsub-deadletter-disabled-dead-letter-topic-not-enabled-for-google-pub-sub-subscri.yaml`](../../pocs/2025/2025_gcloud-pubsub-deadletter-disabled-dead-letter-topic-not-enabled-for-google-pub-sub-subscri.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/pubsub/gcloud-pubsub-deadletter-disabled.yaml
- https://cloud-kb.sentinelone.com/pub/sub-subscriptions-dead-lettering-disabled
- https://docs.cloud.google.com/pubsub/docs/dead-letter-topics
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/googleapis/google-cloud-go/issues/1977
- https://stackoverflow.com/questions/61809319/google-cloud-functions-cant-use-pub-sub-dead-letter-topic
- https://discuss.google.dev/t/deadlettering-is-not-working/122843
- https://oneuptime.com/blog/post/2026-01-26-pubsub-dead-letter-topics/view
- https://cloud.google.com/pubsub/docs/dead-letter-topics
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-dead-letter-topics-in-pubsub-for-failed-message-handling/view
- https://drdroid.io/stack-diagnosis/google-pub-sub-dead-letter-topic-not-found-error-encountered-when-using-google-pub-sub
