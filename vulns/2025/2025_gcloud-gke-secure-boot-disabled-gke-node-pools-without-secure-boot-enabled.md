---
title: 'gcloud-gke-secure-boot-disabled: GKE Node Pools Without Secure Boot Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-gke-secure-boot-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-secure-boot-disabled.yaml
biupoc_url: https://poc.biu.life/ti/jX8RfemIIsbTHtPApsUuvZEvbSLsojhcxC2AQGjzpm-UWXm2dlqOuB4OMnCOl-XKZhSmDTGG0kECkOkuCM38N7Il6IiV7SS3-MSyvBzNJOPGBknWKiDkGoanvN8
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/shielded-gke-nodes
- https://orca.security/resources/blog/gke-nodepool-creating-nodes-without-secure-boot/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/enable-secure-boot.html
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.5.0_L2.audit:15c4be1e92e044392eb590ba9dd87144
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-shielded-gke-nodes-are-enabled
- https://cloud-kb.sentinelone.com/secure-boot-disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-secure-boot-for-shielded-gke-nodes-is-enabled
- https://avd.aquasec.com/misconfig/google/kubernetes/secure-boot-enabled/
- https://github.com/terraform-google-modules/terraform-google-kubernetes-engine/issues/501
- https://stackoverflow.com/questions/67231528/gke-shielded-nodes-enabled-by-default-when-disabled-in-terraform
---

# gcloud-gke-secure-boot-disabled: GKE Node Pools Without Secure Boot Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jX8RfemIIsbTHtPApsUuvZEvbSLsojhcxC2AQGjzpm-UWXm2dlqOuB4OMnCOl-XKZhSmDTGG0kECkOkuCM38N7Il6IiV7SS3-MSyvBzNJOPGBknWKiDkGoanvN8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-gke-secure-boot-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Secure Boot security feature is enabled for your GKE cluster nodes to protect them against malware and rootkits. Secure Boot helps ensure that the system runs only authentic software by verifying the digital signature of all boot components, and halts the boot process if signature verification fails.

## PoC

```yaml
id: gcloud-gke-secure-boot-disabled

info:
  name: GKE Node Pools Without Secure Boot Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Secure Boot security feature is enabled for your GKE cluster nodes to protect them against malware and rootkits. Secure Boot helps ensure that the system runs only authentic software by verifying the digital signature of all boot components, and halts the boot process if signature verification fails.
  impact: |
    Without Secure Boot enabled, cluster nodes are more vulnerable to boot-level and kernel-level malware and rootkits that could compromise the entire node's security.
  remediation: |
    Re-create your node pools with Secure Boot enabled using:
    gcloud container node-pools create POOL_NAME --cluster=CLUSTER_NAME --shielded-secure-boot
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/shielded-gke-nodes
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-secure-boot.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,boot,gcp-cloud-config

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
      gcloud container node-pools describe $nodePoolName --cluster $clusterName --location $location --project $projectId --format="yaml(config.shieldedInstanceConfig.enableSecureBoot)"

    matchers:
      - type: word
        words:
          - "shieldedInstanceConfig: {}"
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Node pool " + nodePoolName + " in GKE cluster " + clusterName + " (" + location + ") of project " + projectId + " does not have Secure Boot enabled"'
# digest: 490a0046304402203d5733acbf3814baba82393e9af6d0be0dc2ed3ccfad787cbc1acb2d5c3f8a2a02207e104212ffe46383682d8ad138d28a4fcf2a0ab5c33418b2f92c368ea36390b2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-secure-boot-disabled-gke-node-pools-without-secure-boot-enabled.yaml`](../../pocs/2025/2025_gcloud-gke-secure-boot-disabled-gke-node-pools-without-secure-boot-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-secure-boot-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/shielded-gke-nodes
- https://orca.security/resources/blog/gke-nodepool-creating-nodes-without-secure-boot/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/enable-secure-boot.html
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.5.0_L2.audit:15c4be1e92e044392eb590ba9dd87144
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-shielded-gke-nodes-are-enabled
- https://cloud-kb.sentinelone.com/secure-boot-disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-secure-boot-for-shielded-gke-nodes-is-enabled
- https://avd.aquasec.com/misconfig/google/kubernetes/secure-boot-enabled/
- https://github.com/terraform-google-modules/terraform-google-kubernetes-engine/issues/501
- https://stackoverflow.com/questions/67231528/gke-shielded-nodes-enabled-by-default-when-disabled-in-terraform
