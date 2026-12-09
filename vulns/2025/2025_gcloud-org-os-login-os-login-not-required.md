---
title: 'gcloud-org-os-login: OS Login Not Required'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-org-os-login
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-os-login.yaml
biupoc_url: https://poc.biu.life/ti/Q4hTaWNETB_j6MCvm_brkTM7KeljLjeOigDY_KAyZoipUeEUoVgaJR9CPdQpocuM1AEylR7Ncod7TqoaqrgY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-os-login.yaml
- https://docs.cloud.google.com/compute/docs/oslogin/manage-oslogin-in-an-org
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshoot-os-login
- https://jpassing.com/2022/03/30/enforcing-the-use-of-os-login-for-accessing-linux-vms-on-google-cloud/
- https://cloud.google.com/compute/docs/oslogin/set-up-oslogin
---

# gcloud-org-os-login: OS Login Not Required

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q4hTaWNETB_j6MCvm_brkTM7KeljLjeOigDY_KAyZoipUeEUoVgaJR9CPdQpocuM1AEylR7Ncod7TqoaqrgY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-org-os-login
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "Require OS Login" constraint policy is enforced at the GCP organization level in order to enable OS Login feature on all newly created Google Cloud projects within your organization. The OS Login provides you with centralized and automated SSH key pair management.

## PoC

```yaml
id: gcloud-org-os-login

info:
  name: OS Login Not Required
  author: princechaddha
  severity: medium
  description: |
    Ensure that "Require OS Login" constraint policy is enforced at the GCP organization level in order to enable OS Login feature on all newly created Google Cloud projects within your organization. The OS Login provides you with centralized and automated SSH key pair management.
  impact: |
    By default, the OS Login feature is disabled for all GCP projects. Without enforced OS Login, SSH keys are not automatically mapped with Cloud IAM users, making it harder to manage access control and revoke compromised credentials.
  remediation: |
    Enable the "Require OS Login" policy at the organization level using the 'gcloud alpha resource-manager org-policies enable-enforce' command with the compute.requireOsLogin constraint.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/enquire-os-login.html
    - https://cloud.google.com/compute/docs/oslogin
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,compute,ssh,gcp-cloud-config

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
      gcloud alpha resource-manager org-policies describe compute.requireOsLogin --organization=$orgId --effective --format="json(booleanPolicy)"

    matchers:
      - type: word
        words:
          - "{}"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not enforced OS Login requirement for centralized SSH key management"'
# digest: 4a0a00473045022100c78a5bb0c09fe46b16b4daf999cc8f524dd378a1f33a894ad819d6574094591a02207b28e25fe7e17483a4c60a34590e1b26bd7eedf8e0302337b599c4704900f835:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-os-login-os-login-not-required.yaml`](../../pocs/2025/2025_gcloud-org-os-login-os-login-not-required.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-os-login.yaml
- https://docs.cloud.google.com/compute/docs/oslogin/manage-oslogin-in-an-org
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshoot-os-login
- https://jpassing.com/2022/03/30/enforcing-the-use-of-os-login-for-accessing-linux-vms-on-google-cloud/
- https://cloud.google.com/compute/docs/oslogin/set-up-oslogin
