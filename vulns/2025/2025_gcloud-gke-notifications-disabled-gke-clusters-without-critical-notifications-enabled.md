---
title: 'gcloud-gke-notifications-disabled: GKE Clusters Without Critical Notifications Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-gke-notifications-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-notifications-disabled.yaml
biupoc_url: https://poc.biu.life/ti/L4XeQ-6EV0NhKuMGimfKqjj3qhtYhr3BHkZjKftrbfHgR1qeBKDRXY_48LIipLpm4UXYTelFRj2nKBrrMklSWaog_un5iIOzqP8Oi4BTKpWYzuCmUNqS91C-ZRxdrnSH
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-notifications
- https://oneuptime.com/blog/post/2026-02-17-how-to-use-gke-notifications-to-get-alerted-on-cluster-upgrade-and-security-events/view
- https://www.binadox.com/blog/binadox-article-enable-notifications/
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-notifications
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-3
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
---

# gcloud-gke-notifications-disabled: GKE Clusters Without Critical Notifications Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/L4XeQ-6EV0NhKuMGimfKqjj3qhtYhr3BHkZjKftrbfHgR1qeBKDRXY_48LIipLpm4UXYTelFRj2nKBrrMklSWaog_un5iIOzqP8Oi4BTKpWYzuCmUNqS91C-ZRxdrnSH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-gke-notifications-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that critical alert notifications are enabled for your Google Kubernetes Engine (GKE) clusters to receive important Pub/Sub messages about upgrades, security bulletins, and other relevant information. This helps you stay informed about potential risks and opportunities for optimization.

## PoC

```yaml
id: gcloud-gke-notifications-disabled

info:
  name: GKE Clusters Without Critical Notifications Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that critical alert notifications are enabled for your Google Kubernetes Engine (GKE) clusters to receive important Pub/Sub messages about upgrades, security bulletins, and other relevant information. This helps you stay informed about potential risks and opportunities for optimization.
  impact: |
    Without critical notifications enabled, you may miss important updates about scheduled upgrades, security bulletins, and new GKE version releases, potentially leading to delayed security patches and unplanned downtime.
  remediation: |
    Enable critical notifications for your GKE clusters using:
    gcloud container clusters update CLUSTER_NAME --notification-config=pubsub=ENABLED,pubsub-topic=projects/PROJECT_ID/topics/TOPIC_NAME
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/concepts/cluster-notifications
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-notifications.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,monitoring,notifications,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let cluster of iterate(template.clusters)){
      cluster = JSON.parse(cluster)
      set("clusterName", cluster.name)
      set("location", cluster.location)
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
      gcloud container clusters list --project $projectId --format="json(name,location)"

    extractors:
      - type: json
        name: clusters
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(notificationConfig.pubsub.enabled)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " does not have critical notifications enabled"'
# digest: 4a0a00473045022071076c1407ad04e4c14023d21296d134488877f3008e4fec21e5f3f2e029095f02210099b205d5014b6da263ec136ed1aa527586e43657564c18edb2c2d9a892f567b5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-notifications-disabled-gke-clusters-without-critical-notifications-enabled.yaml`](../../pocs/2025/2025_gcloud-gke-notifications-disabled-gke-clusters-without-critical-notifications-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-notifications-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-notifications
- https://oneuptime.com/blog/post/2026-02-17-how-to-use-gke-notifications-to-get-alerted-on-cluster-upgrade-and-security-events/view
- https://www.binadox.com/blog/binadox-article-enable-notifications/
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-notifications
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-3
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
