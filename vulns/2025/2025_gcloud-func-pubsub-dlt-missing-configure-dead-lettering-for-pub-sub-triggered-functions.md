---
title: 'gcloud-func-pubsub-dlt-missing: Configure Dead Lettering for Pub/Sub-Triggered Functions'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-pubsub-dlt-missing.yaml
biupoc_url: https://poc.biu.life/ti/LO0fCmA2UtYI6wnZqkK6rVciNGjcv7SjcoZhRjMvRDJndHQRkISL6tWerlh9DtOY2tJxlRCP_11PYnGpFQi2WwavBkH5nE9dojjtxAJJme7Dgu6tBS0wK1hqEH8eee8maYZ-KeXVXIc
references:
- https://docs.cloud.google.com/pubsub/docs/dead-letter-topics
- https://www.binadox.com/blog/binadox-article-enable-dead-lettering-for-pubsub-triggered-functions/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudRun/enable-dead-lettering.html
- https://stackoverflow.com/questions/68764807/gcp-cloud-function-pub-sub-topic-dead-letter
- https://oneuptime.com/blog/post/2026-02-17-how-to-handle-retries-and-dead-letter-topics-in-cloud-functions-for-reliable-event-processing/view
- https://medium.com/@mjkool/dead-lettering-in-google-cloud-pub-sub-5d75968ee350
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudFunction/enable-dead-lettering-for-pubsub-triggered-functions.html
- https://cloud.google.com/pubsub/docs/handling-failures
- https://wahlstrand.dev/posts/2022-04-23-pubsub-with-dlq/
- https://oneuptime.com/blog/post/2026-01-26-pubsub-dead-letter-topics/view
---

# gcloud-func-pubsub-dlt-missing: Configure Dead Lettering for Pub/Sub-Triggered Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LO0fCmA2UtYI6wnZqkK6rVciNGjcv7SjcoZhRjMvRDJndHQRkISL6tWerlh9DtOY2tJxlRCP_11PYnGpFQi2WwavBkH5nE9dojjtxAJJme7Dgu6tBS0wK1hqEH8eee8maYZ-KeXVXIc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Google Cloud functions triggered by Pub/Sub have a Dead-Letter Topic (DLT) configured to handle undeliverable messages. To achieve this, configure your Pub/Sub subscriptions with a maximum number of delivery attempts. If a message cannot be delivered, it will be sent to the designated Dead-Letter Topic (DLT).

## PoC

```yaml
id: gcloud-func-pubsub-dlt-missing

info:
  name: Configure Dead Lettering for Pub/Sub-Triggered Functions
  author: princechaddha
  severity: low
  description: |
    Ensure that Google Cloud functions triggered by Pub/Sub have a Dead-Letter Topic (DLT) configured to handle undeliverable messages. To achieve this, configure your Pub/Sub subscriptions with a maximum number of delivery attempts. If a message cannot be delivered, it will be sent to the designated Dead-Letter Topic (DLT).
  impact: |
    Not having a Dead-Letter Topic for Pub/Sub-triggered functions can result in lost messages and unhandled failures, affecting the reliability of your application.
  remediation: |
    Configure a Dead-Letter Topic for each Pub/Sub-triggered function by setting up the necessary Pub/Sub subscription settings.
  reference:
    - https://cloud.google.com/functions/docs/calling/pubsub#retry
  tags: cloud,devops,gcp,gcloud,google-cloud-functions,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let functionDetail of iterate(template.functions)){
      set("functionName", functionDetail)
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
      gcloud functions list --project $projectId --format="json(name, region)"

    extractors:
      - type: json
        name: functions
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud functions describe $functionName --format="json(eventTrigger.pubsubTopic)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Missing Dead Letter Topic for function: " + functionName + " in Project: " + projectId'
# digest: 4a0a004730450220413fa19c6137c829d6f051961cdbf60971ca8b29c0a50244d60abd051dc20a1a022100ba1ad384103c418a748417d271f5e4cc1d236779ed5599770e04e08915dc0e3d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-func-pubsub-dlt-missing-configure-dead-lettering-for-pub-sub-triggered-functions.yaml`](../../pocs/2025/2025_gcloud-func-pubsub-dlt-missing-configure-dead-lettering-for-pub-sub-triggered-functions.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-pubsub-dlt-missing.yaml
- https://docs.cloud.google.com/pubsub/docs/dead-letter-topics
- https://www.binadox.com/blog/binadox-article-enable-dead-lettering-for-pubsub-triggered-functions/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudRun/enable-dead-lettering.html
- https://stackoverflow.com/questions/68764807/gcp-cloud-function-pub-sub-topic-dead-letter
- https://oneuptime.com/blog/post/2026-02-17-how-to-handle-retries-and-dead-letter-topics-in-cloud-functions-for-reliable-event-processing/view
- https://medium.com/@mjkool/dead-lettering-in-google-cloud-pub-sub-5d75968ee350
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudFunction/enable-dead-lettering-for-pubsub-triggered-functions.html
- https://cloud.google.com/pubsub/docs/handling-failures
- https://wahlstrand.dev/posts/2022-04-23-pubsub-with-dlq/
- https://oneuptime.com/blog/post/2026-01-26-pubsub-dead-letter-topics/view
