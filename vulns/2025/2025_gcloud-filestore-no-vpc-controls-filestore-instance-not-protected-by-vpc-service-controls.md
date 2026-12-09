---
title: 'gcloud-filestore-no-vpc-controls: Filestore Instance Not Protected by VPC Service Controls'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud filestore
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/filestore/gcloud-filestore-no-vpc-controls.yaml
biupoc_url: https://poc.biu.life/ti/_XnKwIEcAcTiBYPgZuSvgKwlNieX_WhsdiyY0Nnrmyu_nIr0kk4fq7bxa0Xvelao2qo9mKk4-LlFLdu0gVBsMGcA5p8B7XeX49aBlJFJwzjuFvpKixdgB_F5RqOl2V3__43bRL0
references:
- https://www.binadox.com/blog/binadox-article-use-vpc-service-controls/
- https://docs.cloud.google.com/filestore/docs/vpc-sc
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/vpc-service-controls/docs/troubleshooting
- https://cloud.google.com/security/vpc-service-controls
- https://www.binadox.com/blog/binadox-article-restrict-client-access/
- https://docs.cloud.google.com/filestore/docs/access-control
---

# gcloud-filestore-no-vpc-controls: Filestore Instance Not Protected by VPC Service Controls

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_XnKwIEcAcTiBYPgZuSvgKwlNieX_WhsdiyY0Nnrmyu_nIr0kk4fq7bxa0Xvelao2qo9mKk4-LlFLdu0gVBsMGcA5p8B7XeX49aBlJFJwzjuFvpKixdgB_F5RqOl2V3__43bRL0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud filestore
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that VPC Service Controls are used to configure a security perimeter around your Google Cloud Filestore instances. VPC Service Controls is a powerful security tool that allows you to restrict access to your cloud resources, including Filestore instances, to specific networks and clients. This helps prevent data exfiltration and enhances the security posture of your cloud environment.

## PoC

```yaml
id: gcloud-filestore-no-vpc-controls

info:
  name: Filestore Instance Not Protected by VPC Service Controls
  author: princechaddha
  severity: medium
  description: |
    Ensure that VPC Service Controls are used to configure a security perimeter around your Google Cloud Filestore instances. VPC Service Controls is a powerful security tool that allows you to restrict access to your cloud resources, including Filestore instances, to specific networks and clients. This helps prevent data exfiltration and enhances the security posture of your cloud environment.
  impact: |
    Without VPC Service Controls, Filestore instances may be vulnerable to unauthorized access and data exfiltration, as there is no security perimeter controlling data flow between resources.
  remediation: |
    Configure VPC Service Controls perimeter to protect your Filestore instances by including the Cloud Filestore API (file.googleapis.com) in the restricted services list and adding your project to the perimeter's protected resources.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/Filestore/use-vpc-service-controls.html
    - https://cloud.google.com/vpc-service-controls/docs/supported-products
  tags: cloud,devops,gcp,gcloud,filestore,security,networking,vpc,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let perimeter of iterate(template.perimeters)){
      set("perimeterName", perimeter.name)
      code(3)
    }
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
      gcloud access-context-manager perimeters list --project $projectId --format="json"

    extractors:
      - type: json
        name: perimeters
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud access-context-manager perimeters describe $perimeterName --format="json(status.restrictedServices)"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "file.googleapis.com"
        negative: true

      - type: word
        words:
          - "restrictedServices"

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " does not have VPC Service Controls configured to protect Filestore instances"'
# digest: 490a00463044022047203b2ac5e8e7a0dd1069752f630b226115d376645bb92272f09926f0840db102201c4ac85f65ae0cfc1003a9a94ece3e630bd6e0bb99bf165707f84b73741b9c04:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-filestore-no-vpc-controls-filestore-instance-not-protected-by-vpc-service-controls.yaml`](../../pocs/2025/2025_gcloud-filestore-no-vpc-controls-filestore-instance-not-protected-by-vpc-service-controls.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/filestore/gcloud-filestore-no-vpc-controls.yaml
- https://www.binadox.com/blog/binadox-article-use-vpc-service-controls/
- https://docs.cloud.google.com/filestore/docs/vpc-sc
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/vpc-service-controls/docs/troubleshooting
- https://cloud.google.com/security/vpc-service-controls
- https://www.binadox.com/blog/binadox-article-restrict-client-access/
- https://docs.cloud.google.com/filestore/docs/access-control
