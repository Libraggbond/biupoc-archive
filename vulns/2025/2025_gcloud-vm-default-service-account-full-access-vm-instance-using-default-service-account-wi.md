---
title: 'gcloud-vm-default-service-account-full-access: VM Instance Using Default Service Account with Full API Access'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-vm-default-service-account-full-access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-default-service-account-full-access.yaml
biupoc_url: https://poc.biu.life/ti/3W4EQX-uqoSjm-7E2Ms2GGlYE_4S11dPjjplMkG5dCuk-bnFlW4NQolu9RCb1iOLm4TM-9D5NnIVwSTyBDsrUC_gC6EaCescSrFLKio2UGj0rkYTT0dUBhkNItXDHWZorWx88zmQalAucEBJ9IWwLA
references:
- https://projectdiscovery.io/blog/gcp-cloud-configuration-review-templates-nuclei-templates-v10-2-0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-default-service-account-full-access.yaml
- https://orca.security/resources/blog/vm-instance-using-the-default-service-account/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-iam-policies/bc-gcp-iam-2
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/default-service-accounts-with-full-access-in-use.html
- https://securitylabs.datadoghq.com/articles/google-cloud-default-service-accounts/
- https://www.sans.org/blog/mitigating-risk-default-service-accounts-google-cloud
- https://cloudanix.com/docs/gcp/audit/gcpcomputemonitoring/rules/vm_instances_least_privilege
- https://cloud-kb.sentinelone.com/instance-default-service-account-used
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/default-service-accounts-in-use.html
---

# gcloud-vm-default-service-account-full-access: VM Instance Using Default Service Account with Full API Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3W4EQX-uqoSjm-7E2Ms2GGlYE_4S11dPjjplMkG5dCuk-bnFlW4NQolu9RCb1iOLm4TM-9D5NnIVwSTyBDsrUC_gC6EaCescSrFLKio2UGj0rkYTT0dUBhkNItXDHWZorWx88zmQalAucEBJ9IWwLA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-vm-default-service-account-full-access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Compute Engine instances are not configured to use the default service account with the Cloud API access scope set to "Allow full access to all Cloud APIs". The principle of least privilege (POLP), also known as the principle of least authority, is the security concept of giving the user/system/service the minimal set of permissions required to successfully perform its tasks.

## PoC

```yaml
id: gcloud-vm-default-service-account-full-access

info:
  name: VM Instance Using Default Service Account with Full API Access
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Compute Engine instances are not configured to use the default service account with the Cloud API access scope set to "Allow full access to all Cloud APIs". The principle of least privilege (POLP), also known as the principle of least authority, is the security concept of giving the user/system/service the minimal set of permissions required to successfully perform its tasks.
  impact: |
    Using default service accounts with full API access violates the principle of least privilege and could allow compromised instances to make unauthorized API calls to any GCP service.
  remediation: |
    Either replace the default service account with a custom one having minimal permissions, or change the access scope to "Allow default access" or "Set access for each API" with only required permissions.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/default-service-accounts-with-full-access-in-use.html
    - https://cloud.google.com/compute/docs/access/service-accounts
  tags: cloud,devops,gcp,gcloud,compute,security,iam,service-account,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let instance of iterate(template.instances)){
      instance = JSON.parse(instance)
      set("instanceName", instance.name)
      set("zone", instance.zone)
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
      gcloud compute instances list --project $projectId --format="json(name,zone.basename())"

    extractors:
      - type: json
        name: instances
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(serviceAccounts[].email,serviceAccounts[].scopes[])"

    matchers:
      - type: word
        words:
          - "compute@developer.gserviceaccount.com"
          - "https://www.googleapis.com/auth/cloud-platform"
        condition: and

    extractors:
      - type: dsl
        dsl:
          - '"VM instance " + instanceName + " in zone " + zone + " of project " + projectId + " is using the default Compute Engine service account with full API access"'
# digest: 4a0a0047304502200d7ad4091f6a0ff34060826a1f14902901761a78be4de2737113f701a7e8e639022100e209dcd0cb14413813d204950308de2f7a6e1b116ddb2a54bd332d8ddbfa0c7e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-default-service-account-full-access-vm-instance-using-default-service-account-wi.yaml`](../../pocs/2025/2025_gcloud-vm-default-service-account-full-access-vm-instance-using-default-service-account-wi.yaml)


## 参考链接

- https://projectdiscovery.io/blog/gcp-cloud-configuration-review-templates-nuclei-templates-v10-2-0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-default-service-account-full-access.yaml
- https://orca.security/resources/blog/vm-instance-using-the-default-service-account/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-iam-policies/bc-gcp-iam-2
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/default-service-accounts-with-full-access-in-use.html
- https://securitylabs.datadoghq.com/articles/google-cloud-default-service-accounts/
- https://www.sans.org/blog/mitigating-risk-default-service-accounts-google-cloud
- https://cloudanix.com/docs/gcp/audit/gcpcomputemonitoring/rules/vm_instances_least_privilege
- https://cloud-kb.sentinelone.com/instance-default-service-account-used
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/default-service-accounts-in-use.html
