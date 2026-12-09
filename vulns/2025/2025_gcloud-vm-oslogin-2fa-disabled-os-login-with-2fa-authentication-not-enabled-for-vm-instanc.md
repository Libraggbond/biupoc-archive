---
title: 'gcloud-vm-oslogin-2fa-disabled: OS Login with 2FA Authentication Not Enabled for VM Instances'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud-vm-oslogin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-oslogin-2fa-disabled.yaml
biupoc_url: https://poc.biu.life/ti/li0TWXxQTed76AK6ILkewW9lIPV-tR7eO5B4jiOCFgnrs5himGOdZsURqlpeL669KhkLbUhwo9c3G9SObGqGK1ly0YUy_ZEwFwhK-cNulxPle49PJDQSt949H1INYgLbWf4bbSfbidXnxkQQlTo
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-oslogin-2fa-disabled.yaml
- https://cloud-kb.sentinelone.com/os-login-2fa-disabled
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-os-login-with-2fa-authentication.html
- https://guides.spectralops.io/docs/d9_gcp_cry_16
- https://docs.cloud.google.com/compute/docs/oslogin/set-up-oslogin
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-os-login-with-two-factor-authentication-on-compute-engine-vms/view
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshoot-os-login
---

# gcloud-vm-oslogin-2fa-disabled: OS Login with 2FA Authentication Not Enabled for VM Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/li0TWXxQTed76AK6ILkewW9lIPV-tR7eO5B4jiOCFgnrs5himGOdZsURqlpeL669KhkLbUhwo9c3G9SObGqGK1ly0YUy_ZEwFwhK-cNulxPle49PJDQSt949H1INYgLbWf4bbSfbidXnxkQQlTo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-vm-oslogin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the OS Login feature enabled at the virtual machine instance level is configured with Two-Factor Authentication (2FA) in order to help protect the access to your Google Cloud VM instances. Two-Factor Authentication (also known as Multi-Factor Authentication - MFA) provides an additional layer of security on top of the existing credentials.

## PoC

```yaml
id: gcloud-vm-oslogin-2fa-disabled

info:
  name: OS Login with 2FA Authentication Not Enabled for VM Instances
  author: princechaddha
  severity: high
  description: |
    Ensure that the OS Login feature enabled at the virtual machine instance level is configured with Two-Factor Authentication (2FA) in order to help protect the access to your Google Cloud VM instances. Two-Factor Authentication (also known as Multi-Factor Authentication - MFA) provides an additional layer of security on top of the existing credentials.
  impact: |
    Without 2FA enabled for OS Login, VM instances are more vulnerable to unauthorized access through compromised credentials.
  remediation: |
    Enable OS Login with 2FA authentication for all VM instances by setting the "enable-oslogin-2fa" metadata key to "TRUE".
  reference:
    - https://cloud.google.com/compute/docs/oslogin/set-up-oslogin
  tags: cloud,devops,gcp,gcloud,compute,security,2fa,gcp-cloud-config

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
      gcloud compute instances list --project $projectId --format="json[](name,zone.basename())"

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
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(metadata.items)" | jq '.items[]? | select(.key=="enable-oslogin-2fa") | .value // "null"'

    matchers:
      - type: word
        words:
          - "FALSE"
          - "null"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"OS Login with 2FA authentication is not enabled for VM instance " + instanceName + " in zone " + zone + " of project " + projectId'
# digest: 4b0a00483046022100ec0b0d38721c46ad2e4dc2ed7079c6e6e8bc50657cc13c48fe68d37bdbdea45502210085d925e1ae3588e7fba54299325473f2ce75a2e8d65c49dfdd57bbec92a760a9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-oslogin-2fa-disabled-os-login-with-2fa-authentication-not-enabled-for-vm-instanc.yaml`](../../pocs/2025/2025_gcloud-vm-oslogin-2fa-disabled-os-login-with-2fa-authentication-not-enabled-for-vm-instanc.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-oslogin-2fa-disabled.yaml
- https://cloud-kb.sentinelone.com/os-login-2fa-disabled
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-os-login-with-2fa-authentication.html
- https://guides.spectralops.io/docs/d9_gcp_cry_16
- https://docs.cloud.google.com/compute/docs/oslogin/set-up-oslogin
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-os-login-with-two-factor-authentication-on-compute-engine-vms/view
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshoot-os-login
