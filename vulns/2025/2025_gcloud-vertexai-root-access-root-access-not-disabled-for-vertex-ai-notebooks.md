---
title: 'gcloud-vertexai-root-access: Root Access Not Disabled for Vertex AI Notebooks'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud vertex ai root access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-root-access.yaml
biupoc_url: https://poc.biu.life/ti/Gf9za9h2pWL2XnwUHB_6n6U4FJYUYGq_KxXt7cEPdcpVNAzk4dV5SPmSPmVdDo-RDSXwhnBj_EWJaGoM-e3daibcX-fPO2bm7zwqdEvtVuMC59NJrVJb_i4B
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/disable-root-access.html
- https://stackoverflow.com/questions/66994050/how-do-i-get-root-access-to-ai-platform-notebook-within-gcp
- https://codelabs.developers.google.com/codelabs/vertex-notebook
- https://stevenalsop.cloud/learn-how-to-securely-run-your-vertex-ai-workbench-jupyter-notebooks-on-google-cloud-f22f64c5a91b
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/manage-access
---

# gcloud-vertexai-root-access: Root Access Not Disabled for Vertex AI Notebooks

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Gf9za9h2pWL2XnwUHB_6n6U4FJYUYGq_KxXt7cEPdcpVNAzk4dV5SPmSPmVdDo-RDSXwhnBj_EWJaGoM-e3daibcX-fPO2bm7zwqdEvtVuMC59NJrVJb_i4B) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud vertex ai root access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that root access to your Google Cloud Vertex AI notebook instances is disabled in order to reduce the risk of accidental or malicious system damage by limiting administrative privileges within the instances. Disabling root access minimizes the risk of unauthorized modifications and helps maintain a more controlled and secure AI environment.

## PoC

```yaml
id: gcloud-vertexai-root-access

info:
  name: Root Access Not Disabled for Vertex AI Notebooks
  author: princechaddha
  severity: high
  description: |
    Ensure that root access to your Google Cloud Vertex AI notebook instances is disabled in order to reduce the risk of accidental or malicious system damage by limiting administrative privileges within the instances. Disabling root access minimizes the risk of unauthorized modifications and helps maintain a more controlled and secure AI environment.
  impact: |
    Allowing root access to Vertex AI notebook instances increases the risk of unauthorized modifications and potential misuse of superuser privileges. This could lead to system damage, data breaches, or compromise of the AI environment.
  remediation: |
    Disable root access for Vertex AI notebook instances using the 'gcloud workbench instances update' command with metadata parameter 'notebook-disable-root=true'. Note that instances must be stopped before updating this configuration.
  reference:
    - https://trendmicro.com/cloudoneconformity/knowledge-base/gcp/VertexAI/disable-root-access.html
    - https://cloud.google.com/vertex-ai/docs/workbench/user-managed/manage-instance
  tags: cloud,devops,gcp,gcloud,vertexai,security,root-access,gcp-cloud-config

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
      gcloud workbench instances describe tm-vertex-ai-notebook-instance --location=us-central1-a --project=$projectId --format="yaml(gceSetup.metadata.notebook-disable-root)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has Vertex AI notebook instances with root access enabled"'
# digest: 4a0a0047304502203fafa09fd627295440cda0833154e362ad16f53551c11446c640eef34c1cd7e8022100a848ce9d7e2f458fe5454494e88df994cefe9ed2657c893fd8d7ac46091c6783:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vertexai-root-access-root-access-not-disabled-for-vertex-ai-notebooks.yaml`](../../pocs/2025/2025_gcloud-vertexai-root-access-root-access-not-disabled-for-vertex-ai-notebooks.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-root-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/disable-root-access.html
- https://stackoverflow.com/questions/66994050/how-do-i-get-root-access-to-ai-platform-notebook-within-gcp
- https://codelabs.developers.google.com/codelabs/vertex-notebook
- https://stevenalsop.cloud/learn-how-to-securely-run-your-vertex-ai-workbench-jupyter-notebooks-on-google-cloud-f22f64c5a91b
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/manage-access
