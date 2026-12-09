---
title: 'gcloud-mig-no-load-balancer: Managed Instance Group Not Using Load Balancer'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcloud-mig-no-load-balancer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-mig-no-load-balancer.yaml
biupoc_url: https://poc.biu.life/ti/oRBq787uxxTpPAxoQXik3jx_YQHrGxwXg3Ve9lMyhb57M2hvIhlBMq8LorjB03-vGBLYDKnCNIyS8ceQLEDSsypF0iDbZ26VrCa7wQKiah7d1LW9Xe23EO9mWQ
references:
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshooting-migs
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/mig-load-balancer-check.html
- https://www.binadox.com/blog/binadox-article-mig-load-balancer-check/
- https://docs.cloud.google.com/compute/docs/instance-groups/adding-an-instance-group-to-a-load-balancer
- https://cve.imfht.com/poc_detail/bc1ff84ffb72aede4957315efe2079f7c6aa6f87
---

# gcloud-mig-no-load-balancer: Managed Instance Group Not Using Load Balancer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oRBq787uxxTpPAxoQXik3jx_YQHrGxwXg3Ve9lMyhb57M2hvIhlBMq8LorjB03-vGBLYDKnCNIyS8ceQLEDSsypF0iDbZ26VrCa7wQKiah7d1LW9Xe23EO9mWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcloud-mig-no-load-balancer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that each Managed Instance Group is using a load balancer to act as an instance group frontend. Google Cloud Managed Instance Groups (MIGs) are groups of virtual machine (VM) instances that you control as a single entity. MIGs support rich features such as autoscaling and autohealing, load balancing, multiple zone coverage, and stateful workloads.

## PoC

```yaml
id: gcloud-mig-no-load-balancer

info:
  name: Managed Instance Group Not Using Load Balancer
  author: princechaddha
  severity: low
  description: |
    Ensure that each Managed Instance Group is using a load balancer to act as an instance group frontend. Google Cloud Managed Instance Groups (MIGs) are groups of virtual machine (VM) instances that you control as a single entity. MIGs support rich features such as autoscaling and autohealing, load balancing, multiple zone coverage, and stateful workloads.
  impact: |
    Without a load balancer, traffic is not evenly distributed among instances, potentially leading to poor performance, reduced availability, and inefficient resource utilization.
  remediation: |
    Configure a load balancer for your Managed Instance Group by creating a backend service and associating it with your MIG. This ensures even traffic distribution and improved availability.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/mig-load-balancer-check.html
    - https://cloud.google.com/compute/docs/instance-groups/adding-an-instance-group-to-a-load-balancer
  tags: cloud,devops,gcp,gcloud,compute,reliability,mig,load-balancer,gcp-cloud-config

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
      gcloud compute backend-services list --project $projectId --format="json(backends[].group)" | grep $instanceGroupName

    matchers:
      - type: word
        words:
          - "name"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"Managed Instance Group " + instanceGroupName + " in project " + projectId + " is not associated with any load balancer backend service"'
# digest: 4b0a00483046022100fd07fe7b5044882943a82b02e5f3f8ef7e7d3637ae16e1fac9da1348c033104d022100fc93be04033ba0417bace21359c56a7b8eeb498cf7486a6b8c9b7b60cce1d4e7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-mig-no-load-balancer-managed-instance-group-not-using-load-balancer.yaml`](../../pocs/2025/2025_gcloud-mig-no-load-balancer-managed-instance-group-not-using-load-balancer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-mig-no-load-balancer.yaml
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshooting-migs
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/mig-load-balancer-check.html
- https://www.binadox.com/blog/binadox-article-mig-load-balancer-check/
- https://docs.cloud.google.com/compute/docs/instance-groups/adding-an-instance-group-to-a-load-balancer
- https://cve.imfht.com/poc_detail/bc1ff84ffb72aede4957315efe2079f7c6aa6f87
