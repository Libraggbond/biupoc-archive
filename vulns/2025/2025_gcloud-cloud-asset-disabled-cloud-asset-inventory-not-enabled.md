---
title: 'gcloud-cloud-asset-disabled: Cloud Asset Inventory Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud cloud asset disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/api/gcloud-vm-os-config-disabled.yaml
biupoc_url: https://poc.biu.life/ti/dSMH32Je2MhGk-ssp8ZPVzQDsOwaF1HdTvF4TWxn_kPa8L4us60TvYz4QCHPVWa_BCXZorDykZKbW_caEntkKjKa7nuBcxt5TiE
references:
- https://stackoverflow.com/questions/72809871/cloud-asset-api-not-enabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudAPI/enabled-cloud-asset-inventory.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:924181c63cbbf8c3207fa25999b47bfd
- https://docs.cloud.google.com/sdk/gcloud/reference/asset
- https://guides.spectralops.io/docs/d9_gcp_ope_04
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:aa2a234eb0e01654aa3ee4a408e7c5bc
- https://cloud.google.com/blog/products/identity-security/improve-visibility-with-four-cloud-asset-inventory-features
- https://docs.cloud.google.com/asset-inventory/docs/monitor-asset-changes
- https://medium.com/@gcpmayanktripathi/how-i-discovered-google-cloud-asset-inventory-and-finally-got-a-grip-on-my-gcp-resources-c9b9e2bbab4c
- https://docs.datadoghq.com/security/default_rules/def-000-39z/
---

# gcloud-cloud-asset-disabled: Cloud Asset Inventory Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dSMH32Je2MhGk-ssp8ZPVzQDsOwaF1HdTvF4TWxn_kPa8L4us60TvYz4QCHPVWa_BCXZorDykZKbW_caEntkKjKa7nuBcxt5TiE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud cloud asset disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Cloud Asset Inventory is enabled for all your GCP projects in order to efficiently manage the history and the inventory of your cloud resources. Google Cloud Asset Inventory is a fully managed metadata inventory service that allows you to view, monitor, analyze, and gain insights for your Google Cloud and Anthos assets. Cloud Asset Inventory is disabled by default in each GCP project.

## PoC

```yaml
id: gcloud-cloud-asset-disabled

info:
  name: Cloud Asset Inventory Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that Cloud Asset Inventory is enabled for all your GCP projects in order to efficiently manage the history and the inventory of your cloud resources. Google Cloud Asset Inventory is a fully managed metadata inventory service that allows you to view, monitor, analyze, and gain insights for your Google Cloud and Anthos assets. Cloud Asset Inventory is disabled by default in each GCP project.
  impact: |
    Not having Cloud Asset Inventory enabled can prevent the organization from having a managed and insightful view over its cloud resources, potentially leading to mismanagement and security risks.
  remediation: |
    Enable the Google Cloud Asset Inventory by activating the Cloud Asset API in each GCP project through the Google Cloud Console or using the `gcloud services enable cloudasset.googleapis.com --project <project-id>` command.
  reference:
    - https://cloud.google.com/asset-inventory/docs
  tags: cloud,devops,gcp,gcloud,cloud-asset,gcp-cloud-config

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
      gcloud services list --project $projectId --enabled --filter="name:cloudasset.googleapis.com" --format="json"

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - '"OS Config service is disabled for Project: " + projectId'
# digest: 4a0a00473045022100c28adedbeb559d545dc0eca6cf3a0004844111370c7d0ede7af66abdff49dcb902204355d8cd6f1790b8802945e4337dff422ab941931047a7e12a390868e7a71b09:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-cloud-asset-disabled-cloud-asset-inventory-not-enabled.yaml`](../../pocs/2025/2025_gcloud-cloud-asset-disabled-cloud-asset-inventory-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/api/gcloud-vm-os-config-disabled.yaml
- https://stackoverflow.com/questions/72809871/cloud-asset-api-not-enabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudAPI/enabled-cloud-asset-inventory.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:924181c63cbbf8c3207fa25999b47bfd
- https://docs.cloud.google.com/sdk/gcloud/reference/asset
- https://guides.spectralops.io/docs/d9_gcp_ope_04
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:aa2a234eb0e01654aa3ee4a408e7c5bc
- https://cloud.google.com/blog/products/identity-security/improve-visibility-with-four-cloud-asset-inventory-features
- https://docs.cloud.google.com/asset-inventory/docs/monitor-asset-changes
- https://medium.com/@gcpmayanktripathi/how-i-discovered-google-cloud-asset-inventory-and-finally-got-a-grip-on-my-gcp-resources-c9b9e2bbab4c
- https://docs.datadoghq.com/security/default_rules/def-000-39z/
