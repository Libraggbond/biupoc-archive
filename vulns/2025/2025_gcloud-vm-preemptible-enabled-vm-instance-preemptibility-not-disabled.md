---
title: 'gcloud-vm-preemptible-enabled: VM Instance Preemptibility Not Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud-vm-preemptible-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-preemptible-enabled.yaml
biupoc_url: https://poc.biu.life/ti/heYokn-ges3jpV-iUA49SlQc16QKlTgGeBBR0OncIoP9kpuIv9tHISGXHQDsnJmxbkdIQiCmecGH3H9Ts3H8WD2FhJrmFrT73WPvg2dbHk-NxZI
references:
- https://cve.imfht.com/poc_detail/d95162f57cd25e42368645bf12476091ddac38fc?lang=en
- https://cve.imfht.com/poc_detail/d95162f57cd25e42368645bf12476091ddac38fc
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-preemptible-enabled.yaml
- https://cloud-kb.sentinelone.com/preemptible-vm-instance-used
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/
- https://docs.cloud.google.com/compute/docs/instances/preemptible
---

# gcloud-vm-preemptible-enabled: VM Instance Preemptibility Not Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/heYokn-ges3jpV-iUA49SlQc16QKlTgGeBBR0OncIoP9kpuIv9tHISGXHQDsnJmxbkdIQiCmecGH3H9Ts3H8WD2FhJrmFrT73WPvg2dbHk-NxZI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-vm-preemptible-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Platform (GCP) projects are not using preemptible virtual machine instances for production and business-critical applications. A preemptible virtual machine (VM) is an instance that you can create and run at a much lower price than normal instances but it can be terminated sooner due to system demands.

## PoC

```yaml
id: gcloud-vm-preemptible-enabled

info:
  name: VM Instance Preemptibility Not Disabled
  author: princechaddha
  severity: high
  description: |
    Ensure that your Google Cloud Platform (GCP) projects are not using preemptible virtual machine instances for production and business-critical applications. A preemptible virtual machine (VM) is an instance that you can create and run at a much lower price than normal instances but it can be terminated sooner due to system demands.
  impact: |
    Preemptible VM instances can be terminated at any time to free up resources for standard VM instances, making them unsuitable for production workloads and potentially causing service disruptions.
  remediation: |
    Re-create your VM instances with preemptibility disabled. Note that you cannot disable preemptibility on an existing instance - you must create a new instance without the preemptible option.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/disable-preemptibility.html
    - https://cloud.google.com/compute/docs/instances/preemptible
  tags: cloud,devops,gcp,gcloud,compute,reliability,preemptible,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let instance of iterate(template.instances)){
      instance = JSON.parse(instance)
      set("instanceName", instance.name)
      set("zone", instance.zone)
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
      gcloud compute instances list --project $projectId --format="json(name,zone.basename())"

    extractors:
      - type: json
        name: instances
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(scheduling.preemptible)"

    matchers:
      - type: word
        words:
          - "true"

    extractors:
      - type: dsl
        dsl:
          - '"VM instance " + instanceName + " in zone " + zone + " of project " + projectId + " is configured as preemptible and may not be suitable for production workloads"'
# digest: 4b0a00483046022100c0513a93a39675e710105757b88a285b42cea4b10d0de21abba6615d3f335d1f022100c1672d6cacacd58532d77684125237e31f787befb25d5fa7d0d1d77a4cb7339d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-preemptible-enabled-vm-instance-preemptibility-not-disabled.yaml`](../../pocs/2025/2025_gcloud-vm-preemptible-enabled-vm-instance-preemptibility-not-disabled.yaml)


## 参考链接

- https://cve.imfht.com/poc_detail/d95162f57cd25e42368645bf12476091ddac38fc?lang=en
- https://cve.imfht.com/poc_detail/d95162f57cd25e42368645bf12476091ddac38fc
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-preemptible-enabled.yaml
- https://cloud-kb.sentinelone.com/preemptible-vm-instance-used
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/
- https://docs.cloud.google.com/compute/docs/instances/preemptible
