---
title: 'gcloud-oslogin-disabled: OS Login Not Enabled for GCP Projects'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcloud oslogin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-oslogin-disabled.yaml
biupoc_url: https://poc.biu.life/ti/MYmWgjOP_F4aHPnT558unC1wfEPMc6GZHrEHAJZ4DxHDOSNw5LDSpX6QKhaWb8zMnwyPRAGk8HczGIuD4Y9vet_FU4McdpsSkRe-t09lEz8
references:
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshoot-os-login
- https://docs.cloud.google.com/compute/docs/oslogin/set-up-oslogin
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-10
- https://cloud-kb.sentinelone.com/os-login-disabled
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:678dcc21c55a1091ef4a5c07f71934fc
- https://dev.to/pkorsch/os-login-issue-on-gcp-this-region-is-not-supported-by-the-os-login-sign-api-at-this-time-5hn5
- https://github.com/flatcar/Flatcar/issues/917
- https://www.reddit.com/r/googlecloud/comments/18ap060/enabling_oslogin_at_a_gcp_project_level/
- https://stackoverflow.com/questions/59718724/google-cloud-compute-engine-os-login-permission-denied-issue
---

# gcloud-oslogin-disabled: OS Login Not Enabled for GCP Projects

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MYmWgjOP_F4aHPnT558unC1wfEPMc6GZHrEHAJZ4DxHDOSNw5LDSpX6QKhaWb8zMnwyPRAGk8HczGIuD4Y9vet_FU4McdpsSkRe-t09lEz8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcloud oslogin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the OS Login feature is enabled at the Google Cloud Platform (GCP) project level in order to provide you with centralized and automated SSH key pair management. OS Login ensures that SSH keys are mapped with Google Cloud IAM users, facilitating centralized management of SSH access.

## PoC

```yaml
id: gcloud-oslogin-disabled

info:
  name: OS Login Not Enabled for GCP Projects
  author: princechaddha
  severity: low
  description: |
    Ensure that the OS Login feature is enabled at the Google Cloud Platform (GCP) project level in order to provide you with centralized and automated SSH key pair management. OS Login ensures that SSH keys are mapped with Google Cloud IAM users, facilitating centralized management of SSH access.
  impact: |
    Without OS Login enabled, managing SSH access becomes decentralized and complex, making it difficult to handle compromised SSH keys or revoke access for specific users across multiple instances.
  remediation: |
    Enable OS Login at the project level by setting the "enable-oslogin" metadata key to "TRUE". Note that enabling OS Login disables metadata-based SSH key configurations on all instances within the project.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/enable-os-login.html
    - https://cloud.google.com/compute/docs/oslogin
  tags: cloud,devops,gcp,gcloud,compute,security,ssh,oslogin,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    code(3)
    for(let instance of iterate(template.instances)){
      instance = JSON.parse(instance)
      set("instanceName", instance.name)
      set("zone", instance.zone)
      code(4)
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
      gcloud compute project-info describe --project $projectId --format="json(commonInstanceMetadata.items)" | jq '.commonInstanceMetadata.items[]? | select(.key=="enable-oslogin") | .value // "null"'

    matchers:
      - type: word
        words:
          - "FALSE"
          - "null"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"OS Login is not enabled at project level for project " + projectId'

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
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(metadata.items)" | jq '.items[]? | select(.key=="enable-oslogin") | .value // "null"'

    matchers:
      - type: word
        words:
          - "FALSE"
          - "null"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"OS Login is not enabled for instance " + instanceName + " in zone " + zone + " of project " + projectId'
# digest: 490a0046304402200645c5e3bb349efa34c33b0df0f765c08f3e6606070dd534685b4387d178b2aa0220495288319a1fed9eb52bab11b609582575ba770d0676ad330a4f5d32cc081fb5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-oslogin-disabled-os-login-not-enabled-for-gcp-projects.yaml`](../../pocs/2025/2025_gcloud-oslogin-disabled-os-login-not-enabled-for-gcp-projects.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-oslogin-disabled.yaml
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshoot-os-login
- https://docs.cloud.google.com/compute/docs/oslogin/set-up-oslogin
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-10
- https://cloud-kb.sentinelone.com/os-login-disabled
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:678dcc21c55a1091ef4a5c07f71934fc
- https://dev.to/pkorsch/os-login-issue-on-gcp-this-region-is-not-supported-by-the-os-login-sign-api-at-this-time-5hn5
- https://github.com/flatcar/Flatcar/issues/917
- https://www.reddit.com/r/googlecloud/comments/18ap060/enabling_oslogin_at_a_gcp_project_level/
- https://stackoverflow.com/questions/59718724/google-cloud-compute-engine-os-login-permission-denied-issue
