---
title: 'gcloud-vertexai-integrity: Integrity Monitoring Not Enabled for Vertex AI Notebooks'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud vertexai integrity
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-integrity.yaml
biupoc_url: https://poc.biu.life/ti/3jtGq4eDrMjIfHUnzebRkcmDfkWjQxBKhfS1HX0QD6vsRvot54PyGH89mDybWBsene5NoneNnfNZdq7g0bc_1NlJ-2Bm12lqqDYAsfnhpFvdQpPoGNnqUAQsiaBN7zM
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-google-cloud-127
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/disable-root-access.html
- https://www.binadox.com/blog/binadox-article-enable-integrity-monitoring/
- https://docs.cloud.google.com/vertex-ai/docs/workbench/reference/rpc/google.cloud.notebooks.v2
- https://docs-cortex.paloaltonetworks.com/r/Cortex-AppSec-Rule-Reference/IaC-Security/AI-And-Machine-Learning/GCP-Vertex-AI-Workbench-user-managed-notebook-has-Integrity-monitoring-disabled-misconfiguration-detected-in-code
- https://issuetracker.google.com/issues/342365071
- https://medium.com/google-cloud/how-to-secure-vertex-ai-in-2026-the-minimum-security-baseline-for-generative-ai-on-google-cloud-cf7982b9ed7a
- https://nuclei-templates.com/vulnerability/dast/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/
- https://docs.trendmicro.com/en-us/documentation/article/trend-micro-cloud-one-main-enable-integrity-monitoring-for-ve
---

# gcloud-vertexai-integrity: Integrity Monitoring Not Enabled for Vertex AI Notebooks

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3jtGq4eDrMjIfHUnzebRkcmDfkWjQxBKhfS1HX0QD6vsRvot54PyGH89mDybWBsene5NoneNnfNZdq7g0bc_1NlJ-2Bm12lqqDYAsfnhpFvdQpPoGNnqUAQsiaBN7zM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud vertexai integrity
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Integrity Monitoring feature is enabled for your Google Cloud Vertex AI notebook instances to automatically check and monitor the runtime boot integrity of your shielded notebook instances using Google Cloud Monitoring. The feature requires Virtual Trusted Platform Module (vTPM) and helps ensure that the boot loader on your instances remains untampered.

## PoC

```yaml
id: gcloud-vertexai-integrity

info:
  name: Integrity Monitoring Not Enabled for Vertex AI Notebooks
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Integrity Monitoring feature is enabled for your Google Cloud Vertex AI notebook instances to automatically check and monitor the runtime boot integrity of your shielded notebook instances using Google Cloud Monitoring. The feature requires Virtual Trusted Platform Module (vTPM) and helps ensure that the boot loader on your instances remains untampered.
  impact: |
    Without integrity monitoring enabled, you cannot verify the boot integrity of your notebook instances. This makes it difficult to detect potential tampering with the boot loader or other security-critical components.
  remediation: |
    Enable integrity monitoring for Vertex AI notebook instances using the 'gcloud workbench instances update' command with --shielded-integrity-monitoring flag set to true. Note that instances must be stopped before updating this configuration.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/VertexAI/enable-integrity-monitoring.html
    - https://cloud.google.com/vertex-ai/docs/workbench/user-managed/manage-instance
  tags: cloud,devops,gcp,gcloud,vertexai,security,integrity,gcp-cloud-config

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
      gcloud workbench instances describe tm-vertex-ai-notebook-instance --location=us-central1-a --project=$projectId --format="yaml(gceSetup.shieldedInstanceConfig.enableIntegrityMonitoring)"

    matchers:
      - type: word
        words:
          - "{}"
          - "null"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has Vertex AI notebook instances without integrity monitoring enabled"'
# digest: 4a0a00473045022100b215d362db9c0383615363d071e45a71b376694eb6a974ce4cbd5db9dec5691502200bc26776e97130ee6e43a1b6763258c4c8d24cc0095b319854af3f8812045dfa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vertexai-integrity-integrity-monitoring-not-enabled-for-vertex-ai-notebooks.yaml`](../../pocs/2025/2025_gcloud-vertexai-integrity-integrity-monitoring-not-enabled-for-vertex-ai-notebooks.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-integrity.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-google-cloud-127
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/disable-root-access.html
- https://www.binadox.com/blog/binadox-article-enable-integrity-monitoring/
- https://docs.cloud.google.com/vertex-ai/docs/workbench/reference/rpc/google.cloud.notebooks.v2
- https://docs-cortex.paloaltonetworks.com/r/Cortex-AppSec-Rule-Reference/IaC-Security/AI-And-Machine-Learning/GCP-Vertex-AI-Workbench-user-managed-notebook-has-Integrity-monitoring-disabled-misconfiguration-detected-in-code
- https://issuetracker.google.com/issues/342365071
- https://medium.com/google-cloud/how-to-secure-vertex-ai-in-2026-the-minimum-security-baseline-for-generative-ai-on-google-cloud-cf7982b9ed7a
- https://nuclei-templates.com/vulnerability/dast/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/
- https://docs.trendmicro.com/en-us/documentation/article/trend-micro-cloud-one-main-enable-integrity-monitoring-for-ve
