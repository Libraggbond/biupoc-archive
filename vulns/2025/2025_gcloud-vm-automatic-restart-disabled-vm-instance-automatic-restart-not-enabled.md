---
title: 'gcloud-vm-automatic-restart-disabled: VM Instance Automatic Restart Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-automatic-restart-disabled.yaml
biupoc_url: https://poc.biu.life/ti/UrFbHZehOZplrB2PfsUj2t1S7TzIcJIsyWaxw0WpZGhi-Cm_YOxtk7KiaN3zcYZbEJgMVYTkVrg6nn1NOnY8oMUVMQ7eaHgkf6VB-CQKyrmajaL38HuvBPM
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-automatic-restart.html
- https://docs.cloud.google.com/compute/docs/instances/setting-vm-host-options
- https://cloud-kb.sentinelone.com/instance-automatic-restart-disabled
- https://hub.prowler.com/check/compute_instance_automatic_restart_enabled
- https://cve.imfht.com/poc_detail/4ded9f78a3fdda708829ddff6abcc2e8ca09b85c
---

# gcloud-vm-automatic-restart-disabled: VM Instance Automatic Restart Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UrFbHZehOZplrB2PfsUj2t1S7TzIcJIsyWaxw0WpZGhi-Cm_YOxtk7KiaN3zcYZbEJgMVYTkVrg6nn1NOnY8oMUVMQ7eaHgkf6VB-CQKyrmajaL38HuvBPM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Google Cloud Compute Engine service restarts automatically your virtual machine instances when they are terminated due to non-user initiated reasons such as maintenance events, hardware, and software failures. The Automatic Restart feature configures the virtual machine restart behavior when an instance crashes or it is terminated by the system.

## PoC

```yaml
id: gcloud-vm-automatic-restart-disabled

info:
  name: VM Instance Automatic Restart Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Google Cloud Compute Engine service restarts automatically your virtual machine instances when they are terminated due to non-user initiated reasons such as maintenance events, hardware, and software failures. The Automatic Restart feature configures the virtual machine restart behavior when an instance crashes or it is terminated by the system.
  impact: |
    Without automatic restart enabled, VM instances that crash or are terminated due to system events will not automatically recover, potentially leading to extended service disruptions.
  remediation: |
    Enable automatic restart for your VM instances. Note that this behavior does not affect any terminations initiated by the user, such as when the instance is taken offline through a user action like calling sudo shutdown.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/enable-automatic-restart.html
    - https://cloud.google.com/compute/docs/instances/setting-instance-scheduling-options
  tags: cloud,devops,gcp,gcloud,compute,reliability,automatic-restart,gcp-cloud-config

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
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(scheduling.automaticRestart)" | jq '. // "false"'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"VM instance " + instanceName + " in zone " + zone + " of project " + projectId + " does not have automatic restart enabled"'
# digest: 4b0a00483046022100b4895a6742c95935939c8a32186a178c403d0ce8b848f679bbfb0f90214693d4022100f1c8aa148c2979fe8e8d37c8f0f493b9b56d27b484cdf78a0bd50b8a4350971e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-automatic-restart-disabled-vm-instance-automatic-restart-not-enabled.yaml`](../../pocs/2025/2025_gcloud-vm-automatic-restart-disabled-vm-instance-automatic-restart-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-automatic-restart-disabled.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-automatic-restart.html
- https://docs.cloud.google.com/compute/docs/instances/setting-vm-host-options
- https://cloud-kb.sentinelone.com/instance-automatic-restart-disabled
- https://hub.prowler.com/check/compute_instance_automatic_restart_enabled
- https://cve.imfht.com/poc_detail/4ded9f78a3fdda708829ddff6abcc2e8ca09b85c
