---
title: 'gcloud-org-allowed-external-ips: Organization Policy for Allowed External IPs Not Configured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud org allowed external ips
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-allowed-external-ips.yaml
biupoc_url: https://poc.biu.life/ti/u7lqq4t4xwyOUhmdDP_qfQdG89NQBlcqID-2oS3DaIGLKHEYCNj-B_iQY9yc5zqc9jsyoFcUJiQvtZX09ByOiPKBSV9Q5VUFp8ud1vHcogDJECkV316US6y9PtYTJlhrC1Rv2nKDOmoR
references:
- https://cloud.google.com/blog/topics/developers-practitioners/limiting-public-ips-google-cloud
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/allowed-external-ips.html
- https://docs.cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints
- https://cloud.google.com/resource-manager/docs/organization-policy/troubleshoot-policies
- https://gauravguptacloud.medium.com/gcp-organisation-policy-4da95095c568
- https://stackoverflow.com/questions/73961645/how-to-add-gcloud-consoles-ips-into-organization-policy
- https://cloud.google.com/compute/docs/ip-addresses/configure-static-external-ip-address
- https://www.binadox.com/blog/binadox-article-allowed-external-ips/
---

# gcloud-org-allowed-external-ips: Organization Policy for Allowed External IPs Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u7lqq4t4xwyOUhmdDP_qfQdG89NQBlcqID-2oS3DaIGLKHEYCNj-B_iQY9yc5zqc9jsyoFcUJiQvtZX09ByOiPKBSV9Q5VUFp8ud1vHcogDJECkV316US6y9PtYTJlhrC1Rv2nKDOmoR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud org allowed external ips
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "Define Allowed External IPs for VM Instances" constraint policy is enforced at the GCP organization level in order to enable you to define the set of virtual machine (VM) instances that are allowed to use external IP addresses. This constraint helps you to minimize your instance's exposure to the Internet.

## PoC

```yaml
id: gcloud-org-allowed-external-ips

info:
  name: Organization Policy for Allowed External IPs Not Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that "Define Allowed External IPs for VM Instances" constraint policy is enforced at the GCP organization level in order to enable you to define the set of virtual machine (VM) instances that are allowed to use external IP addresses. This constraint helps you to minimize your instance's exposure to the Internet.
  impact: |
    By default, all Google Cloud virtual machine instances are allowed to use external IP addresses. Without proper constraints, this increases the attack surface as instances may be unnecessarily exposed to the internet.
  remediation: |
    Configure the "Define Allowed External IPs for VM Instances" policy at the organization level to explicitly specify which VM instances are allowed to have external IP addresses. Use the format: projects/<project-id>/zones/<instance-zone>/instances/<instance-name>.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/allowed-external-ips.html
    - https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,networking,organization,gcp-cloud-config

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
      gcloud alpha resource-manager org-policies describe compute.vmExternalIpAccess --organization=$orgId --effective --format="json(listPolicy.allValues)"

    matchers:
      - type: word
        words:
          - "ALLOW"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " allows all VM instances to use external IP addresses, increasing exposure to the internet"'
# digest: 4a0a00473045022100c25c8cdc695c3a701577a6ebcec287d3426299e54a949dbc3a7e431d463149c90220111bb9000045b42865cb4dc90ed928b750e5c8fa1e9d1daf3e3639f79e7092ef:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-allowed-external-ips-organization-policy-for-allowed-external-ips-not-configure.yaml`](../../pocs/2025/2025_gcloud-org-allowed-external-ips-organization-policy-for-allowed-external-ips-not-configure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-allowed-external-ips.yaml
- https://cloud.google.com/blog/topics/developers-practitioners/limiting-public-ips-google-cloud
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/allowed-external-ips.html
- https://docs.cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints
- https://cloud.google.com/resource-manager/docs/organization-policy/troubleshoot-policies
- https://gauravguptacloud.medium.com/gcp-organisation-policy-4da95095c568
- https://stackoverflow.com/questions/73961645/how-to-add-gcloud-consoles-ips-into-organization-policy
- https://cloud.google.com/compute/docs/ip-addresses/configure-static-external-ip-address
- https://www.binadox.com/blog/binadox-article-allowed-external-ips/
