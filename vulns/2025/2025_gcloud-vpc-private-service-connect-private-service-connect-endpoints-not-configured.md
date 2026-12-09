---
title: 'gcloud-vpc-private-service-connect: Private Service Connect Endpoints Not Configured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud vpc private service connect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-vpc-private-service-connect.yaml
biupoc_url: https://poc.biu.life/ti/Wl_m56mY4ntBYoc1IjZIcQr1hEJhIxErETeB95qZ0ZpfVTiOcduHveMvfQ5dDMnGeRBypJ23Q77ilxoYowdsVd3BHjFXPlfb4NhrZnJHzcpXOPoENTXsjlVWaRNh
references:
- https://cloud.google.com/blog/products/networking/tips-for-troubleshooting-private-service-connect
- https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services
- https://oneuptime.com/blog/post/2026-02-17-how-to-fix-private-service-connect-endpoint-not-connecting-to-published-service/view
- https://cloud.google.com/vpc/docs/private-service-connect
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-private-service-connect-endpoints-to-access-google-apis-in-gcp/view
- https://www.reddit.com/r/googlecloud/comments/1fpno45/connectivity_from_private_service_connect_to_gcs/
- https://docs.cloud.google.com/sql/docs/mysql/configure-private-services-access-and-private-service-connect
- https://codelabs.developers.google.com/codelabs/cloudnet-psc
---

# gcloud-vpc-private-service-connect: Private Service Connect Endpoints Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wl_m56mY4ntBYoc1IjZIcQr1hEJhIxErETeB95qZ0ZpfVTiOcduHveMvfQ5dDMnGeRBypJ23Q77ilxoYowdsVd3BHjFXPlfb4NhrZnJHzcpXOPoENTXsjlVWaRNh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud vpc private service connect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Private Service Connect (PSC) endpoints are configured for your Virtual Private Cloud (VPC) networks. Private Service Connect creates a secure, private tunnel between your VPC network and Google's services (or your own services in another VPC) so traffic never touches the public internet. This enhances security and avoids complexities of managing public connections.

## PoC

```yaml
id: gcloud-vpc-private-service-connect

info:
  name: Private Service Connect Endpoints Not Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that Private Service Connect (PSC) endpoints are configured for your Virtual Private Cloud (VPC) networks. Private Service Connect creates a secure, private tunnel between your VPC network and Google's services (or your own services in another VPC) so traffic never touches the public internet. This enhances security and avoids complexities of managing public connections.
  impact: |
    Without Private Service Connect endpoints, traffic between your VPC and Google services may traverse the public internet, potentially exposing your services to security risks and performance issues.
  remediation: |
    Configure Private Service Connect endpoints for your VPC networks using either the Google Cloud Console or gcloud CLI. Use the 'gcloud compute forwarding-rules create' command with appropriate parameters to set up PSC endpoints.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/VPC/vpc-with-private-service-connect-endpoints.html
    - https://cloud.google.com/vpc/docs/private-service-connect
  tags: cloud,devops,gcp,gcloud,vpc,networking,security,psc,gcp-cloud-config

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
      gcloud compute forwarding-rules list --project=$projectId --filter="target~serviceAttachments" --format="json(name)"

    matchers:
      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has no Private Service Connect endpoints configured"'
# digest: 490a004630440220193adfbc3ad89cd8cdf6ae8283d4f8c14948fae1710ed79e1612788016f8e6d802200aa8ebf5f629f456af0fe3212421be9d01ab0da62c12d0b6cd9ef0f21c895b6c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vpc-private-service-connect-private-service-connect-endpoints-not-configured.yaml`](../../pocs/2025/2025_gcloud-vpc-private-service-connect-private-service-connect-endpoints-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-vpc-private-service-connect.yaml
- https://cloud.google.com/blog/products/networking/tips-for-troubleshooting-private-service-connect
- https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services
- https://oneuptime.com/blog/post/2026-02-17-how-to-fix-private-service-connect-endpoint-not-connecting-to-published-service/view
- https://cloud.google.com/vpc/docs/private-service-connect
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-private-service-connect-endpoints-to-access-google-apis-in-gcp/view
- https://www.reddit.com/r/googlecloud/comments/1fpno45/connectivity_from_private_service_connect_to_gcs/
- https://docs.cloud.google.com/sql/docs/mysql/configure-private-services-access-and-private-service-connect
- https://codelabs.developers.google.com/codelabs/cloudnet-psc
