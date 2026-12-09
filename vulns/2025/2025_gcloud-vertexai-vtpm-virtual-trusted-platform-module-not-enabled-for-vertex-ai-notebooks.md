---
title: 'gcloud-vertexai-vtpm: Virtual Trusted Platform Module Not Enabled for Vertex AI Notebooks'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud vertexai vtpm
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-vtpm.yaml
biupoc_url: https://poc.biu.life/ti/6lmD-iQg_4cVpEwZ6STN1gO8i6HQc3htBuvlXlMBOV6s8N3yM05AxGQvPadMq9hdmemOuqLqzOTGWR6TctYqZWUOUYn-57Nq5iLx3SpHw3xVq2ZyeN3NzfYA73iWh_7IUWJU2JYfp2WQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-vtpm.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-google-cloud-126
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/
- https://www.binadox.com/blog/binadox-article-enable-vtpm/
- https://cve.imfht.com/poc_detail/30a098a510d67cd2f3535fe2387e8b8e49c8e03d
- https://nuclei-templates.com/vulnerability/dast/
---

# gcloud-vertexai-vtpm: Virtual Trusted Platform Module Not Enabled for Vertex AI Notebooks

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6lmD-iQg_4cVpEwZ6STN1gO8i6HQc3htBuvlXlMBOV6s8N3yM05AxGQvPadMq9hdmemOuqLqzOTGWR6TctYqZWUOUYn-57Nq5iLx3SpHw3xVq2ZyeN3NzfYA73iWh_7IUWJU2JYfp2WQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud vertexai vtpm
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Virtual Trusted Platform Module (vTPM) feature is enabled for your Vertex AI notebook instances in order to protect them against persistent and advanced attacks. vTPM safeguards the guest VM's boot process by validating its integrity before and during startup. Additionally, it provides secure generation and protection for encryption keys.

## PoC

```yaml
id: gcloud-vertexai-vtpm

info:
  name: Virtual Trusted Platform Module Not Enabled for Vertex AI Notebooks
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Virtual Trusted Platform Module (vTPM) feature is enabled for your Vertex AI notebook instances in order to protect them against persistent and advanced attacks. vTPM safeguards the guest VM's boot process by validating its integrity before and during startup. Additionally, it provides secure generation and protection for encryption keys.
  impact: |
    Without vTPM enabled, notebook instances lack hardware-based encryption and secure storage for cryptographic keys. This could make them more vulnerable to unauthorized access and tampering with sensitive data.
  remediation: |
    Enable vTPM for Vertex AI notebook instances using the 'gcloud workbench instances update' command with --shielded-vtpm flag set to true. Note that instances must be stopped before updating this configuration.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/VertexAI/enable-vtpm.html
    - https://cloud.google.com/vertex-ai/docs/workbench/user-managed/manage-instance
  tags: cloud,devops,gcp,gcloud,vertexai,security,vtpm,gcp-cloud-config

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
      gcloud workbench instances describe tm-vertex-ai-notebook-instance --location=us-central1-a --project=$projectId --format="yaml(gceSetup.shieldedInstanceConfig.enableVtpm)"

    matchers:
      - type: word
        words:
          - "shieldedInstanceConfig: {}"

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has Vertex AI notebook instances without Virtual Trusted Platform Module (vTPM) enabled"'
# digest: 4b0a004830460221008daab33ee8514bd0a358a39a0c7d5230d9f00695fc2dafcea6cb20b78efe6c1a022100f29c8980ff8d878cdca0220035201e74e8670496e896f4e8c4b6a1f41675ae13:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vertexai-vtpm-virtual-trusted-platform-module-not-enabled-for-vertex-ai-notebooks.yaml`](../../pocs/2025/2025_gcloud-vertexai-vtpm-virtual-trusted-platform-module-not-enabled-for-vertex-ai-notebooks.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-vtpm.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-google-cloud-126
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/
- https://www.binadox.com/blog/binadox-article-enable-vtpm/
- https://cve.imfht.com/poc_detail/30a098a510d67cd2f3535fe2387e8b8e49c8e03d
- https://nuclei-templates.com/vulnerability/dast/
