---
title: 'gcloud-nat-private-subnet-disabled: Cloud NAT Not Enabled for Private Subnets'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud nat private subnet disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/nat/gcloud-nat-private-subnet-disabled.yaml
biupoc_url: https://poc.biu.life/ti/MQYy9Mvjkw5HdJtrSoQAxHSbVZCgBO2Wye1bESOQT0C4g_JaGK9Q9kTdHXIGe0EOrLLrmyvf5LXc65-G2ACGFobqm2GD0YcksYsdK15qq4beDXFQS_n4Hoo
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://cve.imfht.com/poc_detail/dae02ae79f5b9f53ec88f88c6c6128d79b9b2fe8
- https://docs.cloud.google.com/nat/docs/set-up-private-nat
- https://www.binadox.com/blog/binadox-article-enable-cloud-nat-for-private-subnets/
- https://cloud.google.com/blog/products/networking/using-private-nat-for-networks-with-overlapping-ip-spaces
- https://docs.cloud.google.com/nat/docs/troubleshooting
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-cloud-nat-for-gke-clusters-with-private-nodes-in-gcp/view
---

# gcloud-nat-private-subnet-disabled: Cloud NAT Not Enabled for Private Subnets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MQYy9Mvjkw5HdJtrSoQAxHSbVZCgBO2Wye1bESOQT0C4g_JaGK9Q9kTdHXIGe0EOrLLrmyvf5LXc65-G2ACGFobqm2GD0YcksYsdK15qq4beDXFQS_n4Hoo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud nat private subnet disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Cloud NAT is enabled for all private VPC subnets that require outbound access. Cloud NAT enables your VMs and container pods to establish outbound connections to the Internet or other Virtual Private Cloud (VPC) networks. It utilizes a Cloud NAT gateway to manage these connections efficiently.

## PoC

```yaml
id: gcloud-nat-private-subnet-disabled

info:
  name: Cloud NAT Not Enabled for Private Subnets
  author: princechaddha
  severity: medium
  description: |
    Ensure that Cloud NAT is enabled for all private VPC subnets that require outbound access. Cloud NAT enables your VMs and container pods to establish outbound connections to the Internet or other Virtual Private Cloud (VPC) networks. It utilizes a Cloud NAT gateway to manage these connections efficiently.
  impact: |
    If Cloud NAT is not enabled, private subnets may not have outbound access, leading to connectivity issues and potential misconfigurations for workloads requiring internet or inter-network communication.
  remediation: |
    Configure Cloud NAT for all private subnets that require outbound access. Use Compute Engine routers to define NAT configuration and associate them with your VPC subnets.
  reference:
    - https://cloud.google.com/nat/docs/overview
  tags: cloud,devops,gcp,gcloud,google-cloud-nat,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let networkName of iterate(template.networks)){
      set("networkName", networkName)
      code(3)
      for(let subnetDetail of iterate(template.subnets)){
        set("subnetDetail", subnetDetail)
        code(4)
      }
      code(5)
      for(let natGateway of iterate(template.natGateways)){
        set("natGateway", natGateway)
        javascript(1)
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
      gcloud compute networks list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: networks
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute networks subnets list --network=$networkName --project=$projectId --format="json(selfLink,privateIpGoogleAccess)"

    extractors:
      - type: json
        name: subnets
        internal: true
        json:
          - '.[] | {selfLink, privateIpGoogleAccess}'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute routers list --project=$projectId --filter="network:($networkName)" --format="json(name,region)"

    extractors:
      - type: json
        name: routers
        internal: true
        json:
          - '.[] | {name, region}'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute routers nats list --router=$router.name --region=$router.region --format="json(name,subnetworks)"

    extractors:
      - type: json
        name: natGateways
        internal: true
        json:
          - '.[] | {name, subnetworks}'

javascript:
  - code: |
        let subnet = template.subnetDetail;
        let natGateways = template.natGateways;
        let privateIpGoogleAccess = subnet.privateIpGoogleAccess;

        if (privateIpGoogleAccess === "true") {
          let natEnabled = natGateways.some(gw => gw.subnetworks.includes(subnet.selfLink));
          if (!natEnabled) {
            Export(`Cloud NAT is not enabled for private subnet: ${subnet.selfLink} in project: ${template.projectId}`);
          }
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a00463044022010d2a3557469225826eba4a0c8fba27724c5a25126213da6293371db9dd971e90220316e982fbec97caa7003b86431b4cd4226fe0c54be0893ff5fd2dd06cf541b4b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-nat-private-subnet-disabled-cloud-nat-not-enabled-for-private-subnets.yaml`](../../pocs/2025/2025_gcloud-nat-private-subnet-disabled-cloud-nat-not-enabled-for-private-subnets.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/nat/gcloud-nat-private-subnet-disabled.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://cve.imfht.com/poc_detail/dae02ae79f5b9f53ec88f88c6c6128d79b9b2fe8
- https://docs.cloud.google.com/nat/docs/set-up-private-nat
- https://www.binadox.com/blog/binadox-article-enable-cloud-nat-for-private-subnets/
- https://cloud.google.com/blog/products/networking/using-private-nat-for-networks-with-overlapping-ip-spaces
- https://docs.cloud.google.com/nat/docs/troubleshooting
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-cloud-nat-for-gke-clusters-with-private-nodes-in-gcp/view
