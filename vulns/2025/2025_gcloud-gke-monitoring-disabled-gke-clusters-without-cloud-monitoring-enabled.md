---
title: 'gcloud-gke-monitoring-disabled: GKE Clusters Without Cloud Monitoring Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke monitoring
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-monitoring-disabled.yaml
biupoc_url: https://poc.biu.life/ti/tzHaMvrluKy1KyHU5qQV_yF_aX2lYoz5pOaSIx2-bvOJZXajCftn1--VfsqI8zX0rIQHlm9SJyrZesmyXbfZUWR0JcD17d3BGN7x50LycTekfkC_P1yav4U
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-3
- https://www.binadox.com/blog/binadox-article-enable-and-configure-cloud-monitoring/
- https://serverfault.com/questions/1025936/how-to-disable-stackdriver-monitoring-in-google-cloud-kubernetes
- https://pradeepgadde.com/blog/cloud/2024/08/13/gcp-gke-native-monitoring-logging.html
- https://www.skills.google/focuses/19113?parent=catalog
- https://github.com/hashicorp/terraform-provider-google/issues/10308
- https://oneuptime.com/blog/post/2026-01-24-gke-cluster-management/view
- https://hodovi.cc/blog/gke-on-a-budget-disabling-expensive-defaults-for-leaner-clusters/
- https://cast.ai/blog/gke-cluster-optimization-13-tactics-for-a-smoother-k8s-deployment/
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/observability
- https://feedly.com/cve/CVE-2025-28367
- https://cloud.google.com/kubernetes-engine/docs/how-to/configure-automatic-application-monitoring
---

# gcloud-gke-monitoring-disabled: GKE Clusters Without Cloud Monitoring Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tzHaMvrluKy1KyHU5qQV_yF_aX2lYoz5pOaSIx2-bvOJZXajCftn1--VfsqI8zX0rIQHlm9SJyrZesmyXbfZUWR0JcD17d3BGN7x50LycTekfkC_P1yav4U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke monitoring
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Cloud Monitoring is enabled for your Google Kubernetes Engine (GKE) clusters to collect metrics emitted by your Kubernetes applications and the GKE infrastructure. Cloud Monitoring helps track cluster health, application reliability, and performance metrics.

## PoC

```yaml
id: gcloud-gke-monitoring-disabled

info:
  name: GKE Clusters Without Cloud Monitoring Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Cloud Monitoring is enabled for your Google Kubernetes Engine (GKE) clusters to collect metrics emitted by your Kubernetes applications and the GKE infrastructure. Cloud Monitoring helps track cluster health, application reliability, and performance metrics.
  impact: |
    Without monitoring enabled, it becomes difficult to identify and address performance bottlenecks, security threats, and potential failures in your GKE clusters. Basic information such as CPU usage, memory usage, and disk usage would not be available for observability metrics.
  remediation: |
    Enable Cloud Monitoring for your GKE clusters using:
    gcloud container clusters update CLUSTER_NAME --region=REGION --monitoring=SYSTEM,API_SERVER,SCHEDULER,CONTROLLER_MANAGER,DAEMONSET,DEPLOYMENT,HPA,POD,STATEFULSET,STORAGE,CADVISOR,KUBELET,DCGM
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/monitoring
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-and-configure-cloud-monitoring.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,monitoring,observability,gcp-cloud-config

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
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(monitoringService)"

    matchers:
      - type: word
        words:
          - '"monitoringService": "none"'

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " does not have Cloud Monitoring enabled"'
# digest: 4a0a00473045022100c7f351e4167613205be4f5f58df596b99fab803b1b7815cf6fb48597e961dbaa02204d62ac56df1ea09c88adcb73e05ab6d51a11a0c56eb1ed82777c289c8d11e4f2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-monitoring-disabled-gke-clusters-without-cloud-monitoring-enabled.yaml`](../../pocs/2025/2025_gcloud-gke-monitoring-disabled-gke-clusters-without-cloud-monitoring-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-monitoring-disabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-3
- https://www.binadox.com/blog/binadox-article-enable-and-configure-cloud-monitoring/
- https://serverfault.com/questions/1025936/how-to-disable-stackdriver-monitoring-in-google-cloud-kubernetes
- https://pradeepgadde.com/blog/cloud/2024/08/13/gcp-gke-native-monitoring-logging.html
- https://www.skills.google/focuses/19113?parent=catalog
- https://github.com/hashicorp/terraform-provider-google/issues/10308
- https://oneuptime.com/blog/post/2026-01-24-gke-cluster-management/view
- https://hodovi.cc/blog/gke-on-a-budget-disabling-expensive-defaults-for-leaner-clusters/
- https://cast.ai/blog/gke-cluster-optimization-13-tactics-for-a-smoother-k8s-deployment/
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/observability
- https://feedly.com/cve/CVE-2025-28367
- https://cloud.google.com/kubernetes-engine/docs/how-to/configure-automatic-application-monitoring
