---
title: 'gcloud-instance-group-autohealing-disabled: Instance Group Autohealing Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-instance-group-autohealing-disabled.yaml
biupoc_url: https://poc.biu.life/ti/6LPGeGlGHHzlYzJmNz5oLfrbidNmn8vml-QnXUpgB4gUNl6pZgDAx6Ubn2pWAbpU3BbpffPX3W9O3Zo2fuL3GRT60LdZTwvi_d48863v9nNZYwbY-rmOiA
references:
- https://cloud-kb.sentinelone.com/managed-vm-instance-group-automatic-healing-disabled
- https://docs.cloud.google.com/compute/docs/instance-groups/autohealing-instances-in-migs
- https://www.binadox.com/blog/binadox-article-enable-instance-group-autohealing/
- https://hub.prowler.com/check/compute_instance_group_autohealing_enabled
- https://cve.imfht.com/poc_detail/335e8860155a7bfc5224d463fda80e37893af064
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-a-managed-instance-group-with-autohealing-health-checks-on-compute-engine/view
- https://gcpstudyhub.com/blog/managed-instance-groups-in-gcp-autoscaling-autohealing-and-gradual-deployments
---

# gcloud-instance-group-autohealing-disabled: Instance Group Autohealing Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6LPGeGlGHHzlYzJmNz5oLfrbidNmn8vml-QnXUpgB4gUNl6pZgDAx6Ubn2pWAbpU3BbpffPX3W9O3Zo2fuL3GRT60LdZTwvi_d48863v9nNZYwbY-rmOiA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Managed Instance Groups (MIGs) are configured with Autohealing feature. Autohealing allows re-creating virtual machine instances when they become unresponsive. Application-based autohealing improves application availability by relying on a health checking signal that detects application-specific issues such as freezing, crashing, or overloading.

## PoC

```yaml
id: gcloud-instance-group-autohealing-disabled

info:
  name: Instance Group Autohealing Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that your Google Cloud Managed Instance Groups (MIGs) are configured with Autohealing feature. Autohealing allows re-creating virtual machine instances when they become unresponsive. Application-based autohealing improves application availability by relying on a health checking signal that detects application-specific issues such as freezing, crashing, or overloading.
  impact: |
    Without autohealing enabled, your application's availability may be compromised as unhealthy instances will not be automatically detected and replaced, potentially leading to service disruptions.
  remediation: |
    Enable autohealing for your Managed Instance Groups by configuring a health check that monitors instance health. Configure appropriate check intervals, timeouts, and healthy/unhealthy thresholds based on your application requirements.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/enable-instance-group-autohealing.html
    - https://cloud.google.com/compute/docs/instance-groups/autohealing-instances
  tags: cloud,devops,gcp,gcloud,compute,reliability,instance-groups,autohealing,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let instanceGroup of iterate(template.instanceGroups)){
      instanceGroup = JSON.parse(instanceGroup)
      set("instanceGroupName", instanceGroup.name)
      set("zone", instanceGroup.location)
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
      gcloud compute instance-groups managed list --project $projectId --format="json(name,location)"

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
      gcloud compute instance-groups managed describe $instanceGroupName --zone $zone --format="json(autoHealingPolicies[].healthCheck)" | jq '. // "null"'

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Managed Instance Group " + instanceGroupName + " in zone " + zone + " of project " + projectId + " does not have autohealing enabled"'
# digest: 4a0a00473045022100f1f5d48a167241054f5967257fafb86b459228cfd238090926b91f415c431fd90220336f1b02c96c823be76fbec9e845159f634cbb6b9468c5e71319a5f9834b4aa5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-instance-group-autohealing-disabled-instance-group-autohealing-not-enabled.yaml`](../../pocs/2025/2025_gcloud-instance-group-autohealing-disabled-instance-group-autohealing-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-instance-group-autohealing-disabled.yaml
- https://cloud-kb.sentinelone.com/managed-vm-instance-group-automatic-healing-disabled
- https://docs.cloud.google.com/compute/docs/instance-groups/autohealing-instances-in-migs
- https://www.binadox.com/blog/binadox-article-enable-instance-group-autohealing/
- https://hub.prowler.com/check/compute_instance_group_autohealing_enabled
- https://cve.imfht.com/poc_detail/335e8860155a7bfc5224d463fda80e37893af064
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-a-managed-instance-group-with-autohealing-health-checks-on-compute-engine/view
- https://gcpstudyhub.com/blog/managed-instance-groups-in-gcp-autoscaling-autohealing-and-gradual-deployments
