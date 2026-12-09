---
title: 'gcloud-org-resource-locations: Resource Location Restrictions Not Configured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-org-resource-locations
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-resource-locations.yaml
biupoc_url: https://poc.biu.life/ti/c-T1VXG0IW7Y2YMaqrB2J1pIhh9LVFf9lZutGlo4AvfLnrpNiGfoOKFY0ZMdwAMnDP5PwGBE4rk87P3vAtsZLMO5D2_Hxarl4upaXZDB-AVm_fmw
references:
- https://docs.cloud.google.com/organization-policy/restrict-locations
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-organization-policies-to-restrict-resource-locations-in-gcp/view
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/resource-location-restriction.html
- https://serverfault.com/questions/1168170/org-policy-location-restriction-in-google-cloud-vpc-google-compute-subnetwork-d
- https://docs.cloud.google.com/organization-policy/reference/restrict-locations-supported-services
- https://gauravguptacloud.medium.com/gcp-organisation-policy-4da95095c568
- https://www.binadox.com/blog/binadox-article-resource-location-restriction/
- https://cloud.google.com/resource-manager/docs/organization-policy/defining-locations
---

# gcloud-org-resource-locations: Resource Location Restrictions Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c-T1VXG0IW7Y2YMaqrB2J1pIhh9LVFf9lZutGlo4AvfLnrpNiGfoOKFY0ZMdwAMnDP5PwGBE4rk87P3vAtsZLMO5D2_Hxarl4upaXZDB-AVm_fmw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-org-resource-locations
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the locations where location-based cloud resources can be created within your GCP organization are defined using the "Google Cloud Platform - Resource Location Restriction" organization policy. This constraint policy helps you achieve regulatory compliance by explicitly defining the locations allowed to deploy Google Cloud resources for your organization. You can specify multi-regions such as "asia" and "europe" and individual regions such as "us-east1" or "europe-west2" as allowed locations.

## PoC

```yaml
id: gcloud-org-resource-locations

info:
  name: Resource Location Restrictions Not Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that the locations where location-based cloud resources can be created within your GCP organization are defined using the "Google Cloud Platform - Resource Location Restriction" organization policy. This constraint policy helps you achieve regulatory compliance by explicitly defining the locations allowed to deploy Google Cloud resources for your organization. You can specify multi-regions such as "asia" and "europe" and individual regions such as "us-east1" or "europe-west2" as allowed locations.
  impact: |
    Without location restrictions, cloud resources can be deployed to any location, potentially violating data residency requirements and regulatory compliance standards. This could lead to data being stored in unauthorized regions.
  remediation: |
    Configure the "Google Cloud Platform - Resource Location Restriction" policy at the organization level to explicitly specify allowed locations. Use the 'in:' prefix followed by location strings (e.g., in:us-locations, in:us-west1-locations) to define allowed regions.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/resource-location-restriction.html
    - https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,compliance,location,gcp-cloud-config

flow: |
  code(1)
  for(let orgId of iterate(template.orgIds)){
    set("orgId", orgId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud organizations list --format="json(name)"

    extractors:
      - type: json
        name: orgIds
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud alpha resource-manager org-policies describe gcp.resourceLocations --organization=$orgId --effective --format="json(listPolicy.allValues)"

    matchers:
      - type: word
        words:
          - "ALLOW"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not restricted resource locations, allowing resources to be created in any region"'
# digest: 4a0a0047304502203df4e983746be2c4097d0e0621d93433a40450ed1b97938e5257847de50ae425022100f6c3553c3b64818bb61179140254c145104f8edca65345cca1ccf5a905f322e4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-resource-locations-resource-location-restrictions-not-configured.yaml`](../../pocs/2025/2025_gcloud-org-resource-locations-resource-location-restrictions-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-resource-locations.yaml
- https://docs.cloud.google.com/organization-policy/restrict-locations
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-organization-policies-to-restrict-resource-locations-in-gcp/view
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/resource-location-restriction.html
- https://serverfault.com/questions/1168170/org-policy-location-restriction-in-google-cloud-vpc-google-compute-subnetwork-d
- https://docs.cloud.google.com/organization-policy/reference/restrict-locations-supported-services
- https://gauravguptacloud.medium.com/gcp-organisation-policy-4da95095c568
- https://www.binadox.com/blog/binadox-article-resource-location-restriction/
- https://cloud.google.com/resource-manager/docs/organization-policy/defining-locations
