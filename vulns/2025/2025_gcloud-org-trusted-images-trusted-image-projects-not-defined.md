---
title: 'gcloud-org-trusted-images: Trusted Image Projects Not Defined'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud org trusted images
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-trusted-images.yaml
biupoc_url: https://poc.biu.life/ti/XSSq4IGji9RJgtL4eCkVBMqeW6iDtAbIyBfe4VG7oO364db3Wizz5-URT0Vif3vU_t3weI5F2oB258LhDsGbiTcszFV3eBvCseoAq7N8
references:
- https://docs.cloud.google.com/compute/docs/images/restricting-image-access
- https://googlecloudarchitect.us/trusted-images-in-gcp-projects/
- https://hub.guardrails.turbot.com/mods/gcp/controls/gcp-orgpolicy/computeTrustedImageProjects
- https://www.binadox.com/blog/binadox-article-disk-image-restriction/
- https://medium.com/@byronwhitlock/gcp-trusted-image-policy-1dbce98410c9
- https://discuss.google.dev/t/os-images-on-gcp-not-created-by-me/101818
- https://access.redhat.com/solutions/7107992
---

# gcloud-org-trusted-images: Trusted Image Projects Not Defined

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XSSq4IGji9RJgtL4eCkVBMqeW6iDtAbIyBfe4VG7oO364db3Wizz5-URT0Vif3vU_t3weI5F2oB258LhDsGbiTcszFV3eBvCseoAq7N8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud org trusted images
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that only images from trusted Google Cloud Platform (GCP) projects are allowed as the source for boot disks for new virtual machine instances. By enforcing the "Define Trusted Image Projects" policy at the GCP organization level, you can restrict access to disk images so that project members can create boot disks only from images that contain approved software meeting strict security requirements.

## PoC

```yaml
id: gcloud-org-trusted-images

info:
  name: Trusted Image Projects Not Defined
  author: princechaddha
  severity: medium
  description: |
    Ensure that only images from trusted Google Cloud Platform (GCP) projects are allowed as the source for boot disks for new virtual machine instances. By enforcing the "Define Trusted Image Projects" policy at the GCP organization level, you can restrict access to disk images so that project members can create boot disks only from images that contain approved software meeting strict security requirements.
  impact: |
    By default, project members can create persistent disks or copy images using any public or private images they can access through their Cloud IAM roles. Without restrictions, this could allow the use of untrusted or malicious disk images.
  remediation: |
    Configure the "Define Trusted Image Projects" policy at the organization level to explicitly specify trusted projects. Use the format projects/<project-id> where <project-id> is the ID of the trusted Google Cloud project that shares approved disk images.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/disk-image-restriction.html
    - https://cloud.google.com/compute/docs/images/restricting-image-access
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,compute,images,gcp-cloud-config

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
      gcloud alpha resource-manager org-policies describe compute.trustedImageProjects --organization=$orgId --effective --format="json(listPolicy.allValues)"

    matchers:
      - type: word
        words:
          - "ALLOW"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not restricted disk image usage to trusted projects, allowing use of any accessible image"'
# digest: 4a0a00473045022005f8d7d948e798f053737cc794a8fbb90e01c8324aaaa19e76b6d10d7b4fca8e022100f0da87101d6534f35fa4051d23dd04b48e8af55424ee6b92ac604016461f3d68:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-trusted-images-trusted-image-projects-not-defined.yaml`](../../pocs/2025/2025_gcloud-org-trusted-images-trusted-image-projects-not-defined.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-trusted-images.yaml
- https://docs.cloud.google.com/compute/docs/images/restricting-image-access
- https://googlecloudarchitect.us/trusted-images-in-gcp-projects/
- https://hub.guardrails.turbot.com/mods/gcp/controls/gcp-orgpolicy/computeTrustedImageProjects
- https://www.binadox.com/blog/binadox-article-disk-image-restriction/
- https://medium.com/@byronwhitlock/gcp-trusted-image-policy-1dbce98410c9
- https://discuss.google.dev/t/os-images-on-gcp-not-created-by-me/101818
- https://access.redhat.com/solutions/7107992
