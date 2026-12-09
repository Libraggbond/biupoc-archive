---
title: 'gcloud-vm-default-service-account: VM Instance Using Default Service Account'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-vm-default-service-account
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-default-service-account.yaml
biupoc_url: https://poc.biu.life/ti/a0uvodLTOpj3e7EQfw_2T2SahtMgvrSx9Yq7shU0bq-sz9H0hqtcnldvILIFShNm4yvFngss6G7EKUgnWemJHP2v36fzinpQV-xgNkPuIrTG2U5BOviAFQ
references:
- https://orca.security/resources/blog/vm-instance-using-the-default-service-account/
- https://docs.cloud.google.com/compute/docs/access/service-accounts
- https://securitylabs.datadoghq.com/articles/google-cloud-default-service-accounts/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-iam-policies/bc-gcp-iam-1
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/default-service-accounts-in-use.html
- https://orca.security/resources/blog/compute-instance-with-default-service-account/
- https://fabianlee.org/2022/03/31/gcp-vm-instances-running-as-the-compute-engine-default-service-account/
- https://docs.cloud.google.com/iam/docs/best-practices-service-accounts
- https://www.sans.org/blog/mitigating-risk-default-service-accounts-google-cloud
- https://projectdiscovery.io/blog/gcp-cloud-configuration-review-templates-nuclei-templates-v10-2-0
---

# gcloud-vm-default-service-account: VM Instance Using Default Service Account

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a0uvodLTOpj3e7EQfw_2T2SahtMgvrSx9Yq7shU0bq-sz9H0hqtcnldvILIFShNm4yvFngss6G7EKUgnWemJHP2v36fzinpQV-xgNkPuIrTG2U5BOviAFQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-vm-default-service-account
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Compute Engine instances are not configured to use the default Google Cloud service account in order to implement the principle of least privilege (POLP) and secure the access to your cloud resources. The default Compute Engine service account, named <project-number>-compute@developer.gserviceaccount.com, is associated with the Editor role at the project level, which allows read and write access to most Google Cloud Platform (GCP) services.

## PoC

```yaml
id: gcloud-vm-default-service-account

info:
  name: VM Instance Using Default Service Account
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Compute Engine instances are not configured to use the default Google Cloud service account in order to implement the principle of least privilege (POLP) and secure the access to your cloud resources. The default Compute Engine service account, named <project-number>-compute@developer.gserviceaccount.com, is associated with the Editor role at the project level, which allows read and write access to most Google Cloud Platform (GCP) services.
  impact: |
    Using default service accounts with Editor role permissions violates the principle of least privilege and could allow compromised instances to access most GCP services in the project.
  remediation: |
    Create a new service account with minimal required permissions and update VM instances to use it instead of the default Compute Engine service account. Note that this requires stopping and restarting the instances.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/default-service-accounts-in-use.html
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
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(serviceAccounts[].email)"

    matchers:
      - type: word
        words:
          - "compute@developer.gserviceaccount.com"

    extractors:
      - type: dsl
        dsl:
          - '"VM instance " + instanceName + " in zone " + zone + " of project " + projectId + " is using the default Compute Engine service account"'
# digest: 490a00463044022056c433909de7542bcfb57e00e14f55d349a49c2c70b34094a96d1e9bd0c6103b022069f487e8b93417439beb811bb6580f86c41f64454481eea7b2cee02a543494a6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-default-service-account-vm-instance-using-default-service-account.yaml`](../../pocs/2025/2025_gcloud-vm-default-service-account-vm-instance-using-default-service-account.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-default-service-account.yaml
- https://orca.security/resources/blog/vm-instance-using-the-default-service-account/
- https://docs.cloud.google.com/compute/docs/access/service-accounts
- https://securitylabs.datadoghq.com/articles/google-cloud-default-service-accounts/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-iam-policies/bc-gcp-iam-1
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/default-service-accounts-in-use.html
- https://orca.security/resources/blog/compute-instance-with-default-service-account/
- https://fabianlee.org/2022/03/31/gcp-vm-instances-running-as-the-compute-engine-default-service-account/
- https://docs.cloud.google.com/iam/docs/best-practices-service-accounts
- https://www.sans.org/blog/mitigating-risk-default-service-accounts-google-cloud
- https://projectdiscovery.io/blog/gcp-cloud-configuration-review-templates-nuclei-templates-v10-2-0
