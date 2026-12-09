---
title: 'gcloud-vertexai-default-vpc: Default VPC Network In Use for Vertex AI Notebooks'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud vertexai default vpc
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-default-vpc.yaml
biupoc_url: https://poc.biu.life/ti/ZJhdHSOVw5PJ_qmbM7m1h11RqV6afqVvIxuIBPSimNS5YNSZSAzEr_xmY5XauN9fgvRnSTvqVe-dOeWaio-zYN-k7Xc68-lx0Zbhd4Xe7bW_Yz_BfJJrpLNuspk_Wdw
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/vertex-ai/docs/general/vpc-standalone
- https://docs.cloud.google.com/vertex-ai/docs/general/vpc-peering
- https://codelabs.developers.google.com/codelabs/vertex-notebook
- https://discuss.google.dev/t/help-understanding-shared-vpc-private-service-access-and-vertex-ai-notebook/109118
- https://cloud.google.com/blog/products/networking/private-connectivity-to-vertex-workloads/
- https://stackoverflow.com/questions/68071117/network-user-access-issue-while-creating-gcp-ai-platform-notebook-instance
- https://docs.cloud.google.com/vertex-ai/docs/general/troubleshooting-workbench
- https://blog.thecloudside.com/exploring-vertex-ai-workbench-google-cloud-338de45270c1
- https://cloud.google.com/blog/products/ai-machine-learning/creating-a-private-endpoint-on-vertex-ai
---

# gcloud-vertexai-default-vpc: Default VPC Network In Use for Vertex AI Notebooks

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZJhdHSOVw5PJ_qmbM7m1h11RqV6afqVvIxuIBPSimNS5YNSZSAzEr_xmY5XauN9fgvRnSTvqVe-dOeWaio-zYN-k7Xc68-lx0Zbhd4Xe7bW_Yz_BfJJrpLNuspk_Wdw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud vertexai default vpc
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Vertex AI notebook instances are not created within the default Virtual Private Cloud (VPC) network. The default VPC comes with predefined, over-permissive firewall rules that are not included in audit logging. While suitable for quick starts, complex production AI applications with multi-tier architectures may require private network segments or customization.

## PoC

```yaml
id: gcloud-vertexai-default-vpc

info:
  name: Default VPC Network In Use for Vertex AI Notebooks
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Cloud Vertex AI notebook instances are not created within the default Virtual Private Cloud (VPC) network. The default VPC comes with predefined, over-permissive firewall rules that are not included in audit logging. While suitable for quick starts, complex production AI applications with multi-tier architectures may require private network segments or customization.
  impact: |
    The default VPC network comes with predefined, insecure firewall rules that allow broad internal access, SSH, RDP, and ICMP traffic from any source. Additionally, being an auto-mode network, it cannot be used with Cloud VPN or VPC Network Peering features.
  remediation: |
    Re-create Vertex AI notebook instances in a custom VPC network with properly configured subnets and firewall rules. Use the 'gcloud workbench instances create' command with appropriate network and subnet parameters.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/VertexAI/default-vpc-in-use.html
    - https://cloud.google.com/vertex-ai/docs/workbench/user-managed/create-instance
  tags: cloud,devops,gcp,gcloud,vertexai,networking,security,vpc,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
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
      gcloud workbench instances describe tm-vertex-ai-notebook-instance --location=us-central1-a --project=$projectId --format="value(gceSetup.networkInterfaces[].network)"

    matchers:
      - type: word
        words:
          - "networks/default"

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has Vertex AI notebook instances using the default VPC network"'
# digest: 4b0a004830460221009b5d1f2fcfc890c2f05563c6eb9622a256919795802a514c6182274d02a81818022100ebf9b5415abdc9b7966505657741b3d7e08b849035c0849d16be0aa5dcb8d7ed:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vertexai-default-vpc-default-vpc-network-in-use-for-vertex-ai-notebooks.yaml`](../../pocs/2025/2025_gcloud-vertexai-default-vpc-default-vpc-network-in-use-for-vertex-ai-notebooks.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-default-vpc.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/vertex-ai/docs/general/vpc-standalone
- https://docs.cloud.google.com/vertex-ai/docs/general/vpc-peering
- https://codelabs.developers.google.com/codelabs/vertex-notebook
- https://discuss.google.dev/t/help-understanding-shared-vpc-private-service-access-and-vertex-ai-notebook/109118
- https://cloud.google.com/blog/products/networking/private-connectivity-to-vertex-workloads/
- https://stackoverflow.com/questions/68071117/network-user-access-issue-while-creating-gcp-ai-platform-notebook-instance
- https://docs.cloud.google.com/vertex-ai/docs/general/troubleshooting-workbench
- https://blog.thecloudside.com/exploring-vertex-ai-workbench-google-cloud-338de45270c1
- https://cloud.google.com/blog/products/ai-machine-learning/creating-a-private-endpoint-on-vertex-ai
