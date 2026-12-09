---
title: 'gcloud-vertexai-external-ip: External IP Addresses Assigned to Vertex AI Notebooks'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-vertexai-external-ip
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-external-ip.yaml
biupoc_url: https://poc.biu.life/ti/O845TPnH01vT7caji0PvOfYh5nIt-wDmZKDkxWEc6k0RHsXyu6g7f91uFklMFvzh58xF7wzQpndvqWg7P7BbK_bgFcuIbd6eeFrKFdA2X9h_jQKSKskDGLh-Uw1Dy5cWXA
references:
- https://docs.cloud.google.com/vertex-ai/docs/general/netsec-overview
- https://docs.cloud.google.com/vertex-ai/docs/general/vpc-standalone
- https://www.binadox.com/blog/binadox-article-prevent-external-ip-usage/
- https://discuss.google.dev/t/vertexai-notebook-does-not-obtain-shared-vpc-ip/109117/3
- https://stackoverflow.com/questions/69806432/vertex-ai-managed-notebook-get-subnet-ip
- https://codelabs.developers.google.com/codelabs/vertex-psc-googleapis
- https://codelabs.developers.google.com/codelabs/vertex-notebook
- https://discuss.google.dev/t/edit-vertex-ai-workbench-instances-external-ip/146808
- https://stevenalsop.cloud/learn-how-to-securely-run-your-vertex-ai-workbench-jupyter-notebooks-on-google-cloud-f22f64c5a91b
- https://medium.com/google-cloud/remote-to-vertex-ai-workbench-instances-over-an-iap-tunnel-with-vs-code-5c052f2cc7fa
---

# gcloud-vertexai-external-ip: External IP Addresses Assigned to Vertex AI Notebooks

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O845TPnH01vT7caji0PvOfYh5nIt-wDmZKDkxWEc6k0RHsXyu6g7f91uFklMFvzh58xF7wzQpndvqWg7P7BbK_bgFcuIbd6eeFrKFdA2X9h_jQKSKskDGLh-Uw1Dy5cWXA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-vertexai-external-ip
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that external IP addresses are not assigned to your Google Cloud Vertex AI notebook instances, in order to help prevent data exfiltration, maintain network isolation, and meet stringent compliance requirements. Vertex AI notebook instances with an assigned external IP address can communicate with the public internet or resources in other VPC networks, which may violate security policies.

## PoC

```yaml
id: gcloud-vertexai-external-ip

info:
  name: External IP Addresses Assigned to Vertex AI Notebooks
  author: princechaddha
  severity: medium
  description: |
    Ensure that external IP addresses are not assigned to your Google Cloud Vertex AI notebook instances, in order to help prevent data exfiltration, maintain network isolation, and meet stringent compliance requirements. Vertex AI notebook instances with an assigned external IP address can communicate with the public internet or resources in other VPC networks, which may violate security policies.
  impact: |
    Assigning external IP addresses to notebook instances exposes them directly to the Internet, bypassing certain security controls. This increases the risk of unauthorized access, potential vulnerabilities, and data exfiltration.
  remediation: |
    Re-create Vertex AI notebook instances without external IP addresses using the 'gcloud workbench instances create' command with --disable-public-ip flag. Example: gcloud workbench instances create INSTANCE_NAME --disable-public-ip
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/VertexAI/prevent-external-ip-usage.html
    - https://cloud.google.com/vertex-ai/docs/workbench/user-managed/manage-instance
  tags: cloud,devops,gcp,gcloud,vertexai,security,networking,gcp-cloud-config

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
      gcloud workbench instances describe tm-vertex-ai-notebook-instance --location=us-central1-a --project=$projectId --format="yaml(gceSetup.disablePublicIp)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has Vertex AI notebook instances with external IP addresses enabled"'
# digest: 4a0a0047304502206b8cab9d698ed9f4177859d3256fe52c1eb954938c92c81e7b4af186c551ec20022100f088f4ac582da61bdfd232ed2e0ce6a428113cd5a1e690284b8783342f6895c3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vertexai-external-ip-external-ip-addresses-assigned-to-vertex-ai-notebooks.yaml`](../../pocs/2025/2025_gcloud-vertexai-external-ip-external-ip-addresses-assigned-to-vertex-ai-notebooks.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-external-ip.yaml
- https://docs.cloud.google.com/vertex-ai/docs/general/netsec-overview
- https://docs.cloud.google.com/vertex-ai/docs/general/vpc-standalone
- https://www.binadox.com/blog/binadox-article-prevent-external-ip-usage/
- https://discuss.google.dev/t/vertexai-notebook-does-not-obtain-shared-vpc-ip/109117/3
- https://stackoverflow.com/questions/69806432/vertex-ai-managed-notebook-get-subnet-ip
- https://codelabs.developers.google.com/codelabs/vertex-psc-googleapis
- https://codelabs.developers.google.com/codelabs/vertex-notebook
- https://discuss.google.dev/t/edit-vertex-ai-workbench-instances-external-ip/146808
- https://stevenalsop.cloud/learn-how-to-securely-run-your-vertex-ai-workbench-jupyter-notebooks-on-google-cloud-f22f64c5a91b
- https://medium.com/google-cloud/remote-to-vertex-ai-workbench-instances-over-an-iap-tunnel-with-vs-code-5c052f2cc7fa
