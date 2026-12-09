---
title: 'gcloud-org-ip-forwarding: VM IP Forwarding Not Restricted'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud org ip forwarding
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-ip-forwarding.yaml
biupoc_url: https://poc.biu.life/ti/Y5I9UAJs4GcuuZVmf8xnSqUfxdAQaPFjLvrKTSPUffdYhc2hy76m4sjGHfTfZFjGx2uQ5mIS3WhwOqPj97R8BvCPTIwYtwS5RDk
references:
- https://www.binadox.com/blog/binadox-article-enable-ip-forwarding-restriction-policy/
- https://cloud.google.com/resource-manager/docs/organization-policy/overview
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:070a74cc3fb663370961b8b46c476915
- https://orca.security/resources/blog/vm-instance-with-ip-forwarding-enabled/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-ip-forwarding-enabled.yaml
- https://gauravguptacloud.medium.com/gcp-organisation-policy-4da95095c568
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-12
- https://cve.imfht.com/poc_detail/034923d1d85a619d8ce4b64ae65b109cc256a409
- https://support.icompaas.com/support/solutions/articles/62000233020-4-6-ensure-that-ip-forwarding-is-not-enabled-on-instances-automated-
- https://portal.nutanix.com/page/documents/details?targetId=Nutanix-Cloud-Clusters-Google-Cloud:nc2-clusters-google-cloud-policy-constraints-c.html
---

# gcloud-org-ip-forwarding: VM IP Forwarding Not Restricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y5I9UAJs4GcuuZVmf8xnSqUfxdAQaPFjLvrKTSPUffdYhc2hy76m4sjGHfTfZFjGx2uQ5mIS3WhwOqPj97R8BvCPTIwYtwS5RDk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud org ip forwarding
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the virtual machine (VM) instances allowed to use IP forwarding, that belong to your project, folder, or organization, are defined using the "Restrict VM IP Forwarding" policy. This constraint policy helps you improve security and achieve regulatory compliance by explicitly defining the resource name of the VM instances allowed to use IP forwarding.

## PoC

```yaml
id: gcloud-org-ip-forwarding

info:
  name: VM IP Forwarding Not Restricted
  author: princechaddha
  severity: medium
  description: |
    Ensure that the virtual machine (VM) instances allowed to use IP forwarding, that belong to your project, folder, or organization, are defined using the "Restrict VM IP Forwarding" policy. This constraint policy helps you improve security and achieve regulatory compliance by explicitly defining the resource name of the VM instances allowed to use IP forwarding.
  impact: |
    By default, any virtual machine instance can enable IP forwarding in any VPC network. When IP forwarding is enabled on a VM's network interface, it allows the VM to act as a router and receive traffic addressed to other destinations, which could be exploited for malicious purposes.
  remediation: |
    Configure the "Restrict VM IP Forwarding" policy at the organization level to explicitly specify which VM instances can use IP forwarding. Use the format projects/<project-id>/zones/<instance-zone>/instances/<instance-name> or under: prefix for broader scopes.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/enable-ip-forwarding-restriction-policy.html
    - https://cloud.google.com/vpc/docs/using-instance-ip-forwarding
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,networking,ip-forwarding,gcp-cloud-config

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
      gcloud alpha resource-manager org-policies describe compute.vmCanIpForward --organization=$orgId --effective --format="json(listPolicy.allValues)"

    matchers:
      - type: word
        words:
          - "ALLOW"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not restricted VM IP forwarding, allowing any instance to act as a router"'
# digest: 4b0a00483046022100a9c706069b51d6a531502e5a5c4a175fde39028e88cbbc0cbcbaed5904eafaa3022100ff33716ed3446d15482a57c2a5d1e4089dc0cb9f82b6711c2325192a5bf90717:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-ip-forwarding-vm-ip-forwarding-not-restricted.yaml`](../../pocs/2025/2025_gcloud-org-ip-forwarding-vm-ip-forwarding-not-restricted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-ip-forwarding.yaml
- https://www.binadox.com/blog/binadox-article-enable-ip-forwarding-restriction-policy/
- https://cloud.google.com/resource-manager/docs/organization-policy/overview
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:070a74cc3fb663370961b8b46c476915
- https://orca.security/resources/blog/vm-instance-with-ip-forwarding-enabled/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-ip-forwarding-enabled.yaml
- https://gauravguptacloud.medium.com/gcp-organisation-policy-4da95095c568
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-12
- https://cve.imfht.com/poc_detail/034923d1d85a619d8ce4b64ae65b109cc256a409
- https://support.icompaas.com/support/solutions/articles/62000233020-4-6-ensure-that-ip-forwarding-is-not-enabled-on-instances-automated-
- https://portal.nutanix.com/page/documents/details?targetId=Nutanix-Cloud-Clusters-Google-Cloud:nc2-clusters-google-cloud-policy-constraints-c.html
