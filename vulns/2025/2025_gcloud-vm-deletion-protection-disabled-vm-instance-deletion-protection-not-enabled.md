---
title: 'gcloud-vm-deletion-protection-disabled: VM Instance Deletion Protection Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud vm deletion protection disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-deletion-protection-disabled.yaml
biupoc_url: https://poc.biu.life/ti/DvjxQndWs0NqHUnEmghRmJTkzk40GoxsjK7brndzMQtZaTRV84R5nnU_jYQHHkwGiwtibU77UcAJz5I06XpAhOuFbiJ0Rv6rrWELIxwpQTNPtPdnVoatXQ
references:
- https://docs.cloud.google.com/compute/docs/instances/preventing-accidental-vm-deletion
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-deletion-protection-disabled.yaml
- https://cloud-kb.sentinelone.com/vm-instance-deletion-protection-missing
- https://serverfault.com/questions/1055394/unable-to-delete-vm-instance-delete-button-is-disabled
- https://stackoverflow.com/questions/64091200/gcp-delete-compute-engine-vm-instances-without-enabling-the-billing
- https://docs.cloud.google.com/compute/docs/samples/compute-delete-protection-create
- https://hub.prowler.com/check/compute_instance_deletion_protection_enabled
- https://docs.cloud.google.com/compute/docs/samples/compute-delete-protection-set
---

# gcloud-vm-deletion-protection-disabled: VM Instance Deletion Protection Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DvjxQndWs0NqHUnEmghRmJTkzk40GoxsjK7brndzMQtZaTRV84R5nnU_jYQHHkwGiwtibU77UcAJz5I06XpAhOuFbiJ0Rv6rrWELIxwpQTNPtPdnVoatXQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud vm deletion protection disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your production Google Compute Engine instances have Deletion Protection feature enabled in order to protect them from being accidentally deleted. With Deletion Protection safety feature enabled, you have the guarantee that your VM instances cannot be accidentally deleted and make sure that your production environment remains safe.

## PoC

```yaml
id: gcloud-vm-deletion-protection-disabled

info:
  name: VM Instance Deletion Protection Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that your production Google Compute Engine instances have Deletion Protection feature enabled in order to protect them from being accidentally deleted. With Deletion Protection safety feature enabled, you have the guarantee that your VM instances cannot be accidentally deleted and make sure that your production environment remains safe.
  impact: |
    Without deletion protection enabled, production and mission-critical VM instances are at risk of accidental deletion, which could lead to service disruptions and data loss.
  remediation: |
    Enable deletion protection for your production VM instances. You can enable this feature for an existing instance regardless of its current status - stopping the instance is not required.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/enable-deletion-protection.html
    - https://cloud.google.com/compute/docs/instances/preventing-accidental-vm-deletion
  tags: cloud,devops,gcp,gcloud,compute,security,deletion-protection,gcp-cloud-config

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
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(deletionProtection)" | jq '. // "false"'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"VM instance " + instanceName + " in zone " + zone + " of project " + projectId + " does not have deletion protection enabled"'
# digest: 4b0a00483046022100d3af7f9f8f93b54425c5f333a2314dc0278531b556dbe4ce8bc4b420e81759f6022100826d0a7d7e9501700210e89f90294cafdfc5b4f7ae6ea65f0e29581e4037085b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-deletion-protection-disabled-vm-instance-deletion-protection-not-enabled.yaml`](../../pocs/2025/2025_gcloud-vm-deletion-protection-disabled-vm-instance-deletion-protection-not-enabled.yaml)


## 参考链接

- https://docs.cloud.google.com/compute/docs/instances/preventing-accidental-vm-deletion
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-deletion-protection-disabled.yaml
- https://cloud-kb.sentinelone.com/vm-instance-deletion-protection-missing
- https://serverfault.com/questions/1055394/unable-to-delete-vm-instance-delete-button-is-disabled
- https://stackoverflow.com/questions/64091200/gcp-delete-compute-engine-vm-instances-without-enabling-the-billing
- https://docs.cloud.google.com/compute/docs/samples/compute-delete-protection-create
- https://hub.prowler.com/check/compute_instance_deletion_protection_enabled
- https://docs.cloud.google.com/compute/docs/samples/compute-delete-protection-set
