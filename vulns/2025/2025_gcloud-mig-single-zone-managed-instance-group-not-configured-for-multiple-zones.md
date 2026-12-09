---
title: 'gcloud-mig-single-zone: Managed Instance Group Not Configured for Multiple Zones'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcloud mig single zone
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-mig-single-zone.yaml
biupoc_url: https://poc.biu.life/ti/5YuBoL5rqikCDIN0s_Pm7eS-C2-IjCIaQ4rLlyLW5WxQx1UYC3GDeC1Ld_w8ltqLcpj5szo-BxRKv8UsIYc9fgQUrTTOBvoB9uOXQnukd-nLgOelWf2FXRhPueRYvAyLfijC
references:
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshooting-migs
- https://stackoverflow.com/questions/59821327/gcp-cant-create-multi-zone-managed-instance-group
- https://docs.cloud.google.com/compute/docs/instance-groups/distributing-instances-with-regional-instance-groups
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-a-regional-managed-instance-group-for-high-availability-across-zones/view
- https://hub.prowler.com/check/compute_instance_group_multiple_zones
- https://cve.imfht.com/poc_detail/20d6bc8cdaba857ff5f2465cf8f139f7e07bfe9a
- https://docs.cloud.google.com/compute/docs/instance-groups/create-zonal-mig
---

# gcloud-mig-single-zone: Managed Instance Group Not Configured for Multiple Zones

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5YuBoL5rqikCDIN0s_Pm7eS-C2-IjCIaQ4rLlyLW5WxQx1UYC3GDeC1Ld_w8ltqLcpj5szo-BxRKv8UsIYc9fgQUrTTOBvoB9uOXQnukd-nLgOelWf2FXRhPueRYvAyLfijC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcloud mig single zone
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Managed Instance Groups (MIGs) are spread across multiple zones within a Google Cloud region for high availability and fault tolerance. Spreading application load across multiple Google Cloud zones with MIGs is crucial for enhancing the availability, resilience, and performance of your application. When you allocate your MIG instances across multiple zones, you can guarantee the continuous availability and functionality of your application even during failures or outages.

## PoC

```yaml
id: gcloud-mig-single-zone

info:
  name: Managed Instance Group Not Configured for Multiple Zones
  author: princechaddha
  severity: low
  description: |
    Ensure that Managed Instance Groups (MIGs) are spread across multiple zones within a Google Cloud region for high availability and fault tolerance. Spreading application load across multiple Google Cloud zones with MIGs is crucial for enhancing the availability, resilience, and performance of your application. When you allocate your MIG instances across multiple zones, you can guarantee the continuous availability and functionality of your application even during failures or outages.
  impact: |
    Single-zone MIGs are vulnerable to zone-level failures, which could cause complete application downtime. This reduces availability and resilience of your applications.
  remediation: |
    Re-create your Managed Instance Groups with multiple zones configuration. Select "Multiple zones" for location, choose a region and desired zones, and set "Target distribution shape" to "Even" for balanced instance distribution.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/mig-multiple-zones.html
    - https://cloud.google.com/compute/docs/instance-groups/distributing-instances-with-regional-instance-groups
  tags: cloud,devops,gcp,gcloud,compute,reliability,mig,zones,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let instanceGroup of iterate(template.instanceGroups)){
      set("instanceGroupName", instanceGroup.name)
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
      gcloud compute instance-groups list --project $projectId --only-managed --format="json(name)"

    extractors:
      - type: json
        name: instanceGroups
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute instance-groups managed describe $instanceGroupName --format="json(distributionPolicy.zones)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Managed Instance Group " + instanceGroupName + " in project " + projectId + " is not configured to run instances across multiple zones"'
# digest: 4b0a00483046022100f6f5fbd63b6c07b669913549144ae2eb2e9b0680673ccd2da7daf953ddde4fc2022100af56920ce185b9ae06857c9fef77d37a9278cb0b67518f7eb2633b13f0bc80e5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-mig-single-zone-managed-instance-group-not-configured-for-multiple-zones.yaml`](../../pocs/2025/2025_gcloud-mig-single-zone-managed-instance-group-not-configured-for-multiple-zones.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-mig-single-zone.yaml
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshooting-migs
- https://stackoverflow.com/questions/59821327/gcp-cant-create-multi-zone-managed-instance-group
- https://docs.cloud.google.com/compute/docs/instance-groups/distributing-instances-with-regional-instance-groups
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-a-regional-managed-instance-group-for-high-availability-across-zones/view
- https://hub.prowler.com/check/compute_instance_group_multiple_zones
- https://cve.imfht.com/poc_detail/20d6bc8cdaba857ff5f2465cf8f139f7e07bfe9a
- https://docs.cloud.google.com/compute/docs/instance-groups/create-zonal-mig
