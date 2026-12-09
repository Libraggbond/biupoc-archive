---
title: 'gcloud-vertexai-monitoring: Cloud Monitoring Not Enabled for Vertex AI Notebooks'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-vertexai-monitoring
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-monitoring.yaml
biupoc_url: https://poc.biu.life/ti/odZh3Q9oMeqAgnUFbh5zBG76ciwH_IW65tk1DmPfXoTs_2W_CvcAOry2dAyyT3zG_lesWKp0oyF0FaOb8cZ3ZmEztApF99Ay3pAs1Kxna0yv3XNB-r3C8_s
references:
- https://www.binadox.com/blog/binadox-article-enable-cloud-monitoring/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/vertex-ai/docs/general/troubleshooting-workbench
- https://medium.com/google-cloud/monitoring-resource-usage-of-google-cloud-vertexai-jupyterlab-notebooks-c23f45e41d01
- https://docs.cloud.google.com/vertex-ai/docs/model-monitoring/set-up-model-monitoring
---

# gcloud-vertexai-monitoring: Cloud Monitoring Not Enabled for Vertex AI Notebooks

> 数据来源：[BiuPoC](https://poc.biu.life/ti/odZh3Q9oMeqAgnUFbh5zBG76ciwH_IW65tk1DmPfXoTs_2W_CvcAOry2dAyyT3zG_lesWKp0oyF0FaOb8cZ3ZmEztApF99Ay3pAs1Kxna0yv3XNB-r3C8_s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-vertexai-monitoring
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Cloud Monitoring is enabled for your Vertex AI notebook instances in order to gain visibility into their health and performance. Cloud Monitoring reports system and application metrics such as disk, CPU, network, and processes. This allows you to identify issues like resource bottlenecks or errors proactively. To enable the monitoring feature, you must install the Cloud Monitoring agent when you create your notebook instance.

## PoC

```yaml
id: gcloud-vertexai-monitoring

info:
  name: Cloud Monitoring Not Enabled for Vertex AI Notebooks
  author: princechaddha
  severity: medium
  description: |
    Ensure that Cloud Monitoring is enabled for your Vertex AI notebook instances in order to gain visibility into their health and performance. Cloud Monitoring reports system and application metrics such as disk, CPU, network, and processes. This allows you to identify issues like resource bottlenecks or errors proactively. To enable the monitoring feature, you must install the Cloud Monitoring agent when you create your notebook instance.
  impact: |
    Without Cloud Monitoring enabled, you lack visibility into the health and performance of your notebook instances, making it difficult to detect and troubleshoot issues proactively. This can lead to degraded performance or service disruptions.
  remediation: |
    Re-create Vertex AI notebook instances with Cloud Monitoring enabled by using the 'gcloud workbench instances create' command with metadata parameter 'install-monitoring-agent=true'.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/VertexAI/enable-cloud-monitoring.html
    - https://cloud.google.com/vertex-ai/docs/workbench/user-managed/manage-instance
  tags: cloud,devops,gcp,gcloud,vertexai,security,monitoring,gcp-cloud-config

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
      gcloud workbench instances describe tm-vertex-ai-notebook-instance --location=us-central1-a --project=$projectId --format="yaml(gceSetup.metadata.install-monitoring-agent)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has Vertex AI notebook instances without Cloud Monitoring enabled"'
# digest: 4a0a00473045022100c7bc99ba5cc3d543c53777ced4301fa9ece255d153202432c143fedcfab4955602206bc1d563f849b0db4fdcec3fc5d0fbf18372948eefe863ebdd7828364902ebe5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vertexai-monitoring-cloud-monitoring-not-enabled-for-vertex-ai-notebooks.yaml`](../../pocs/2025/2025_gcloud-vertexai-monitoring-cloud-monitoring-not-enabled-for-vertex-ai-notebooks.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-monitoring.yaml
- https://www.binadox.com/blog/binadox-article-enable-cloud-monitoring/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/vertex-ai/docs/general/troubleshooting-workbench
- https://medium.com/google-cloud/monitoring-resource-usage-of-google-cloud-vertexai-jupyterlab-notebooks-c23f45e41d01
- https://docs.cloud.google.com/vertex-ai/docs/model-monitoring/set-up-model-monitoring
