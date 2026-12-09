---
title: 'gcloud-persistent-disks-suspended-vms: Persistent Disks Attached to Suspended Virtual Machines'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud persistent disks suspended vms
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-persistent-disks-suspended-vms.yaml
biupoc_url: https://poc.biu.life/ti/vFzPYebzgA-fqiqnKxWYnzicLROJmI2udFz_IJd42IAYn-_-vzpaKIx5hOr1WCOpwndvWbsJKt0q9zlMPEL3GsTWMX8cvH7m0Az03FGCv0r79ytU4qOovwdFh6t69jj7F-JdWA
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/persistent-disks-attached-to-suspended-vms.html
- https://www.binadox.com/blog/binadox-article-persistent-disks-attached-to-suspended-vms/
- https://docs.cloud.google.com/compute/docs/disks/persistent-disks
- https://cloud.google.com/compute/docs/instance-groups/suspended-and-stopped-vms-in-mig
- https://cloud.google.com/blog/products/compute/save-by-suspending-vms-on-google-compute-engine
- https://docs.cloud.google.com/compute/docs/instances/suspend-resume-instance
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/persistent-disks-attached-to-suspended-vms.html
---

# gcloud-persistent-disks-suspended-vms: Persistent Disks Attached to Suspended Virtual Machines

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vFzPYebzgA-fqiqnKxWYnzicLROJmI2udFz_IJd42IAYn-_-vzpaKIx5hOr1WCOpwndvWbsJKt0q9zlMPEL3GsTWMX8cvH7m0Az03FGCv0r79ytU4qOovwdFh6t69jj7F-JdWA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud persistent disks suspended vms
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that persistent disks are not attached to suspended virtual machine (VM) instances in your Google Cloud environment. Persistent disks attached to suspended VMs continue to incur charges even when the VM is not running, leading to unnecessary costs.

## PoC

```yaml
id: gcloud-persistent-disks-suspended-vms

info:
  name: Persistent Disks Attached to Suspended Virtual Machines
  author: princechaddha
  severity: high
  description: |
    Ensure that persistent disks are not attached to suspended virtual machine (VM) instances in your Google Cloud environment. Persistent disks attached to suspended VMs continue to incur charges even when the VM is not running, leading to unnecessary costs.
  impact: |
    Keeping persistent disks attached to suspended VMs results in ongoing storage charges without active utilization, increasing cloud infrastructure costs unnecessarily.
  remediation: |
    Identify and detach persistent disks from suspended VMs, or delete the disks if they are no longer needed to optimize cloud resource costs.
  reference:
    - https://cloud.google.com/compute/docs/disks
  tags: cloud,devops,gcp,gcloud,compute,storage,cost-optimization,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let disk of iterate(template.disks)){
      disk = JSON.parse(disk)
      set("diskName", disk.name)
      set("zone", disk.zone)
      code(3)
      for(let instanceUrl of iterate(template.instanceUrls)){
        set("instanceUrl", instanceUrl)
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
      gcloud compute disks list --project $projectId --format="json(name,zone.basename())"

    extractors:
      - type: json
        name: disks
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute disks describe $diskName --zone $zone --project $projectId --format="json(users[])" | jq -r '.[] // "null"'

    extractors:
      - type: json
        name: instanceUrls
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute instances describe $instanceUrl --zone $zone --project $projectId --format="json(status)"

    matchers:
      - type: word
        words:
          - "SUSPENDED"
          - "SUSPENDING"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Persistent disk " + diskName + " is attached to suspended VM instance in zone " + zone + " of project " + projectId'
# digest: 4a0a004730450221008bfa43d9704681d117af15a9074e4b129945d39e9bc4097d5b36aff8c306391a022002bf2c21d7a6539cb2fc5ee06736e2254f5f773d2888a6780a08e05925edd06a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-persistent-disks-suspended-vms-persistent-disks-attached-to-suspended-virtual-machi.yaml`](../../pocs/2025/2025_gcloud-persistent-disks-suspended-vms-persistent-disks-attached-to-suspended-virtual-machi.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-persistent-disks-suspended-vms.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/persistent-disks-attached-to-suspended-vms.html
- https://www.binadox.com/blog/binadox-article-persistent-disks-attached-to-suspended-vms/
- https://docs.cloud.google.com/compute/docs/disks/persistent-disks
- https://cloud.google.com/compute/docs/instance-groups/suspended-and-stopped-vms-in-mig
- https://cloud.google.com/blog/products/compute/save-by-suspending-vms-on-google-compute-engine
- https://docs.cloud.google.com/compute/docs/instances/suspend-resume-instance
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/persistent-disks-attached-to-suspended-vms.html
