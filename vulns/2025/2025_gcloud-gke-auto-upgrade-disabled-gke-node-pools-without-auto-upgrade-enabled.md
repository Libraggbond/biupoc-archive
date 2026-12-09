---
title: 'gcloud-gke-auto-upgrade-disabled: GKE Node Pools Without Auto-Upgrade Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-auto-upgrade-disabled.yaml
biupoc_url: https://poc.biu.life/ti/H7e1ySRozQRqa2ECKkurGUKDjOTrdErsElsipOKLs1sytXpRWAhONDfGdDEBZpR7yhBn1PSpBeHL1cxz8w4LvfwZsqT5PoVtS2C9r5UYeYJC27ZLHck9kn6RsG8
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/node-auto-upgrades
- https://stackoverflow.com/questions/64756426/how-do-i-disable-auto-upgrades-for-gke-masters-not-just-node-pools
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.5.0_L1.audit:38a05b6bdcb199906665fbd7a6ce0473
- https://fabianlee.org/2022/05/17/gcp-enabling-autoupgrade-for-node-pools-to-reduce-manual-maintenance/
- https://cloud.google.com/kubernetes-engine/docs/how-to/node-auto-upgrades#disable
- https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/upgrades
- https://cve.imfht.com/poc_detail/e6b9c6d21ce525c7c623306e03cd2eca70b00409
- https://medium.com/@narayanmurgod/gke-nodepool-was-recreated-despite-the-auto-upgrade-disabled-8ec740df2451
---

# gcloud-gke-auto-upgrade-disabled: GKE Node Pools Without Auto-Upgrade Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H7e1ySRozQRqa2ECKkurGUKDjOTrdErsElsipOKLs1sytXpRWAhONDfGdDEBZpR7yhBn1PSpBeHL1cxz8w4LvfwZsqT5PoVtS2C9r5UYeYJC27ZLHck9kn6RsG8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Auto-Upgrade feature is enabled for all the nodes running within your Google Kubernetes Engine (GKE) clusters. This feature helps you keep your cluster nodes up to date with the latest supported version of Kubernetes, automatically applying security fixes and new functionalities.

## PoC

```yaml
id: gcloud-gke-auto-upgrade-disabled

info:
  name: GKE Node Pools Without Auto-Upgrade Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Auto-Upgrade feature is enabled for all the nodes running within your Google Kubernetes Engine (GKE) clusters. This feature helps you keep your cluster nodes up to date with the latest supported version of Kubernetes, automatically applying security fixes and new functionalities.
  impact: |
    Without auto-upgrades enabled, cluster nodes may run outdated Kubernetes versions, missing critical security patches and feature updates, which could expose your clusters to known vulnerabilities.
  remediation: |
    Enable auto-upgrade for your GKE cluster node pools using:
    gcloud container node-pools update POOL_NAME --cluster=CLUSTER_NAME --region=REGION --enable-autoupgrade
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/node-auto-upgrades
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-auto-upgrade.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,updates,maintenance,gcp-cloud-config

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
      for(let nodePool of iterate(template.nodePools)){
        nodePool = JSON.parse(nodePool)
        set("nodePoolName", nodePool.name)
        code(4)
      }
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
      gcloud container node-pools list --cluster $clusterName --location $location --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: nodePools
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud container node-pools describe $nodePoolName --cluster $clusterName --location $location --project $projectId --format="yaml(management.autoUpgrade)"

    matchers:
      - type: word
        words:
          - "management: {}"
          - "null"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Node pool " + nodePoolName + " in GKE cluster " + clusterName + " (" + location + ") of project " + projectId + " does not have auto-upgrade enabled"'
# digest: 490a004630440220700f02c7f46cd893d2c350339f69038c82b95ec459197553400b3c9ae36a7a5c022017f38313e61466940c8968ad08c60f7db19c39f299c9f68fccdc28f1633f1645:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-auto-upgrade-disabled-gke-node-pools-without-auto-upgrade-enabled.yaml`](../../pocs/2025/2025_gcloud-gke-auto-upgrade-disabled-gke-node-pools-without-auto-upgrade-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-auto-upgrade-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/node-auto-upgrades
- https://stackoverflow.com/questions/64756426/how-do-i-disable-auto-upgrades-for-gke-masters-not-just-node-pools
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.5.0_L1.audit:38a05b6bdcb199906665fbd7a6ce0473
- https://fabianlee.org/2022/05/17/gcp-enabling-autoupgrade-for-node-pools-to-reduce-manual-maintenance/
- https://cloud.google.com/kubernetes-engine/docs/how-to/node-auto-upgrades#disable
- https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/upgrades
- https://cve.imfht.com/poc_detail/e6b9c6d21ce525c7c623306e03cd2eca70b00409
- https://medium.com/@narayanmurgod/gke-nodepool-was-recreated-despite-the-auto-upgrade-disabled-8ec740df2451
