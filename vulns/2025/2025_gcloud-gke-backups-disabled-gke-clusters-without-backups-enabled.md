---
title: 'gcloud-gke-backups-disabled: GKE Clusters Without Backups Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-backups-disabled.yaml
biupoc_url: https://poc.biu.life/ti/so4ek7POaJc9ts27UDSzgUtpeDCHCywL0vImCU12k_E_mlKRu6QZhMKv84KNrxwWujMezKdy0DnIkKvdoe9p_hBXrqN9yi6_0-6iswD4g-GPTw
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/add-on/backup-for-gke/concepts/backup-for-gke
- https://docs.cloud.google.com/kubernetes-engine/docs/add-on/backup-for-gke/how-to/disable-gke-cluster
- https://docs.cloud.google.com/kubernetes-engine/docs/add-on/backup-for-gke/how-to/enable-gke-cluster
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-gke-backup-for-google-cloud-to-create-scheduled-cluster-backups/view
- https://docs.cloud.google.com/kubernetes-engine/docs/add-on/backup-for-gke/how-to/install
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
---

# gcloud-gke-backups-disabled: GKE Clusters Without Backups Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/so4ek7POaJc9ts27UDSzgUtpeDCHCywL0vImCU12k_E_mlKRu6QZhMKv84KNrxwWujMezKdy0DnIkKvdoe9p_hBXrqN9yi6_0-6iswD4g-GPTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that backups are enabled for your Google Kubernetes Engine (GKE) clusters to protect your workloads and enable disaster recovery capabilities. GKE backups capture both configuration and volume data, allowing selective or comprehensive restoration of workloads, which is valuable for disaster recovery, CI/CD pipelines, workload cloning, and managing upgrades.

## PoC

```yaml
id: gcloud-gke-backups-disabled

info:
  name: GKE Clusters Without Backups Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that backups are enabled for your Google Kubernetes Engine (GKE) clusters to protect your workloads and enable disaster recovery capabilities. GKE backups capture both configuration and volume data, allowing selective or comprehensive restoration of workloads, which is valuable for disaster recovery, CI/CD pipelines, workload cloning, and managing upgrades.
  impact: |
    Without backups enabled, you risk potential data loss and extended downtime in case of disasters, and lack the ability to efficiently roll back workloads, migrate between clusters, or clone environments for testing and development.
  remediation: |
    Enable backups for your GKE clusters using:
    gcloud container clusters update CLUSTER_NAME --region=REGION --update-addons=BackupRestore=ENABLED
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/backup-restore
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-cluster-backups.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,backup,disaster-recovery,gcp-cloud-config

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
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(addonsConfig.gkeBackupAgentConfig.enabled)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " does not have backups enabled"'
# digest: 490a0046304402207090814fc020658847b199ab5d4485e1db92675fa3a269d7fa3980acd227b2b00220707cc7dd2c4ed9e6f7e341f85d2b7e11df710fd9749220bd49b7ad7898eb3532:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-backups-disabled-gke-clusters-without-backups-enabled.yaml`](../../pocs/2025/2025_gcloud-gke-backups-disabled-gke-clusters-without-backups-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-backups-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/add-on/backup-for-gke/concepts/backup-for-gke
- https://docs.cloud.google.com/kubernetes-engine/docs/add-on/backup-for-gke/how-to/disable-gke-cluster
- https://docs.cloud.google.com/kubernetes-engine/docs/add-on/backup-for-gke/how-to/enable-gke-cluster
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-gke-backup-for-google-cloud-to-create-scheduled-cluster-backups/view
- https://docs.cloud.google.com/kubernetes-engine/docs/add-on/backup-for-gke/how-to/install
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
