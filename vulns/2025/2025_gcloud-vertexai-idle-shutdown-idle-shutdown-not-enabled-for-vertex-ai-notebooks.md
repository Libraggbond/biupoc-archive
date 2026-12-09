---
title: 'gcloud-vertexai-idle-shutdown: Idle Shutdown Not Enabled for Vertex AI Notebooks'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud vertex ai idle shutdown
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-idle-shutdown.yaml
biupoc_url: https://poc.biu.life/ti/R2RUwS-6_WUkuTpBEW43uSgWGoCKDxQyug8a0aTDlKPbYuOW5Qd2gqY9k7XXFCotFFsq3FzoZ_yC3KtEgl_r2lFtqNZqyVfcXPk-JhCsE2rIFS7tbAwj0W9kGzc
references:
- https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/idle-shutdown
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/enable-idle-shutdown.html
- https://stackoverflow.com/questions/76729946/user-managed-notebook-auto-shut-down
- https://www.binadox.com/blog/binadox-article-enable-idle-shutdown/
- https://docs.cloud.google.com/vertex-ai/docs/general/troubleshooting-workbench
- https://www.doit.com/blog/automatically-shut-down-vertex-ai-user-managed-notebooks/
- https://gcpdiag.dev/rules/notebooks/BP/2023_004/
---

# gcloud-vertexai-idle-shutdown: Idle Shutdown Not Enabled for Vertex AI Notebooks

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R2RUwS-6_WUkuTpBEW43uSgWGoCKDxQyug8a0aTDlKPbYuOW5Qd2gqY9k7XXFCotFFsq3FzoZ_yC3KtEgl_r2lFtqNZqyVfcXPk-JhCsE2rIFS7tbAwj0W9kGzc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud vertex ai idle shutdown
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Idle Shutdown feature is enabled for your Google Cloud Vertex AI notebook instances to optimize costs. Inactive notebook instances continue to incur charges, and Idle Shutdown automatically stops them after a period of inactivity (i.e., no running commands or UI connections), reducing unneeded spending. Vertex AI stops charging for CPUs/GPUs once the notebook instance is shut down.

## PoC

```yaml
id: gcloud-vertexai-idle-shutdown

info:
  name: Idle Shutdown Not Enabled for Vertex AI Notebooks
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Idle Shutdown feature is enabled for your Google Cloud Vertex AI notebook instances to optimize costs. Inactive notebook instances continue to incur charges, and Idle Shutdown automatically stops them after a period of inactivity (i.e., no running commands or UI connections), reducing unneeded spending. Vertex AI stops charging for CPUs/GPUs once the notebook instance is shut down.
  impact: |
    Without idle shutdown enabled, inactive notebook instances continue to run and incur unnecessary charges for compute resources. While disk storage charges may still apply, enabling idle shutdown helps optimize costs by automatically stopping unused instances.
  remediation: |
    Enable idle shutdown for Vertex AI notebook instances using the 'gcloud workbench instances update' command with metadata parameter 'idle-timeout-seconds'. Example: --metadata 'idle-timeout-seconds=10800' for 3-hour timeout.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/VertexAI/enable-idle-shutdown.html
    - https://cloud.google.com/vertex-ai/docs/workbench/user-managed/manage-instance
  tags: cloud,devops,gcp,gcloud,vertexai,cost-optimization,gcp-cloud-config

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
      gcloud workbench instances describe tm-vertex-ai-notebook-instance --location=us-central1-a --project=$projectId --format="yaml(gceSetup.metadata.idle-timeout-seconds)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has Vertex AI notebook instances without idle shutdown enabled"'
# digest: 4b0a004830460221009b5693adc0278a31a62b47630197300145b36b00d470c8893ef5d2f19430607e0221008385cf51bd01f9652405b3344f8326549d4abcc49d876d73eb136a14818582d0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vertexai-idle-shutdown-idle-shutdown-not-enabled-for-vertex-ai-notebooks.yaml`](../../pocs/2025/2025_gcloud-vertexai-idle-shutdown-idle-shutdown-not-enabled-for-vertex-ai-notebooks.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-idle-shutdown.yaml
- https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/idle-shutdown
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/enable-idle-shutdown.html
- https://stackoverflow.com/questions/76729946/user-managed-notebook-auto-shut-down
- https://www.binadox.com/blog/binadox-article-enable-idle-shutdown/
- https://docs.cloud.google.com/vertex-ai/docs/general/troubleshooting-workbench
- https://www.doit.com/blog/automatically-shut-down-vertex-ai-user-managed-notebooks/
- https://gcpdiag.dev/rules/notebooks/BP/2023_004/
