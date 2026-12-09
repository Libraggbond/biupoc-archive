---
title: 'gcloud-gke-release-channel-disabled: GKE Clusters Without Release Channel Configuration'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-release-channel-disabled.yaml
biupoc_url: https://poc.biu.life/ti/iq9sVFcgyOyG96r5Z0A8FSMxwb3Veyoo_I9q8aFP0AT84hNCgoiOqcKiOOGR-haDeHErH42f4HuH_zgkxbS1SWUU2m70ypwDpamjG4gjQwWbzCa4gDckBQFRmfGCufSvqeC-
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/release-channels
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/release-channels
- https://cloud.google.com/blog/products/containers-kubernetes/announcing-gke-extended-support
- https://oneuptime.com/blog/post/2026-02-09-gke-release-channels-version-management/view
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.7.0_L1.audit:443b24882d611a6ce402e8cc1904088a
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
- https://discuss.google.dev/t/unintended-force-gke-cluster-control-plane-upgrade-before-eol-with-no-release-channel/124398
- https://stackoverflow.com/questions/60768378/gke-finding-your-clusters-release-channel
- https://gcpstudyhub.com/blog/gke-node-auto-upgrades-rapid-regular-and-stable-release-channels
- https://endoflife.date/google-kubernetes-engine
---

# gcloud-gke-release-channel-disabled: GKE Clusters Without Release Channel Configuration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iq9sVFcgyOyG96r5Z0A8FSMxwb3Veyoo_I9q8aFP0AT84hNCgoiOqcKiOOGR-haDeHErH42f4HuH_zgkxbS1SWUU2m70ypwDpamjG4gjQwWbzCa4gDckBQFRmfGCufSvqeC-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Kubernetes Engine (GKE) clusters are subscribed to either Regular or Stable release channels to automate version management and upgrades. Release channels automatically select cluster versions to provide a balance between new features and stability, while ensuring critical security patches are delivered.

## PoC

```yaml
id: gcloud-gke-release-channel-disabled

info:
  name: GKE Clusters Without Release Channel Configuration
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Kubernetes Engine (GKE) clusters are subscribed to either Regular or Stable release channels to automate version management and upgrades. Release channels automatically select cluster versions to provide a balance between new features and stability, while ensuring critical security patches are delivered.
  impact: |
    Without a proper release channel configured, clusters may miss important security patches and version upgrades, potentially exposing them to known vulnerabilities and missing out on critical feature updates.
  remediation: |
    Configure a release channel for your GKE clusters using:
    gcloud container clusters update CLUSTER_NAME --region=REGION --release-channel regular
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/concepts/release-channels
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/automate-version-upgrades.html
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
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="value(releaseChannel.channel)"

    matchers:
      - type: word
        words:
          - "RAPID"
          - "null"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " is not configured with Regular or Stable release channel"'
# digest: 4a0a004730450221008c9f7b2b208b173d69c6d13aae09ac4ccb2f97e2ed3071db66d415f1d4be25f20220212a589e436f40508bdd69433a658ac11c9cce334a498a63f953cf5d5bd72370:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-release-channel-disabled-gke-clusters-without-release-channel-configuration.yaml`](../../pocs/2025/2025_gcloud-gke-release-channel-disabled-gke-clusters-without-release-channel-configuration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-release-channel-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/release-channels
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/release-channels
- https://cloud.google.com/blog/products/containers-kubernetes/announcing-gke-extended-support
- https://oneuptime.com/blog/post/2026-02-09-gke-release-channels-version-management/view
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.7.0_L1.audit:443b24882d611a6ce402e8cc1904088a
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
- https://discuss.google.dev/t/unintended-force-gke-cluster-control-plane-upgrade-before-eol-with-no-release-channel/124398
- https://stackoverflow.com/questions/60768378/gke-finding-your-clusters-release-channel
- https://gcpstudyhub.com/blog/gke-node-auto-upgrades-rapid-regular-and-stable-release-channels
- https://endoflife.date/google-kubernetes-engine
