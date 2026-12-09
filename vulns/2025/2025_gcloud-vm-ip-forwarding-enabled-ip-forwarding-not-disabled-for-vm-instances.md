---
title: 'gcloud-vm-ip-forwarding-enabled: IP Forwarding Not Disabled for VM Instances'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-vm-ip-forwarding-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-ip-forwarding-enabled.yaml
biupoc_url: https://poc.biu.life/ti/gkGKJwF5hv6K6Rck2GZ3ydd8u4Q5BdeAjeBe5gRedoVT5ZVPowBKFkTMeDQhl_Ge7bymLeL2Gro8wRJMgG9nJrQkEimPAwUjwSqOOwMmWyX3TGoEpGypBg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-ip-forwarding-enabled.yaml
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:070a74cc3fb663370961b8b46c476915
- https://stackoverflow.com/questions/45994148/google-cloud-vm-instance-how-to-turn-on-ip-forwarding
- https://serverfault.com/questions/887843/how-to-turn-on-ip-forwarding-for-interface-if-forwarding-rule-was-already-create
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/google/compute/ip-forwarding-disabled.md
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-12
- https://docs.cloud.google.com/vpc/docs/using-routes
- https://cloudanix.com/docs/gcp/audit/gcpcomputemonitoring/rules/ip_forwarding_disabled
- https://docs.datadoghq.com/security/default_rules/def-000-tqp/
---

# gcloud-vm-ip-forwarding-enabled: IP Forwarding Not Disabled for VM Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gkGKJwF5hv6K6Rck2GZ3ydd8u4Q5BdeAjeBe5gRedoVT5ZVPowBKFkTMeDQhl_Ge7bymLeL2Gro8wRJMgG9nJrQkEimPAwUjwSqOOwMmWyX3TGoEpGypBg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-vm-ip-forwarding-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that IP Forwarding feature is not enabled at the Google Compute Engine instance level for security and compliance reasons, as instances with IP Forwarding enabled act as routers/packet forwarders. Because IP forwarding is rarely required, except when the virtual machine (VM) is used as a network virtual appliance, each Google Cloud VM instance should be reviewed to decide whether IP forwarding is really needed.

## PoC

```yaml
id: gcloud-vm-ip-forwarding-enabled

info:
  name: IP Forwarding Not Disabled for VM Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that IP Forwarding feature is not enabled at the Google Compute Engine instance level for security and compliance reasons, as instances with IP Forwarding enabled act as routers/packet forwarders. Because IP forwarding is rarely required, except when the virtual machine (VM) is used as a network virtual appliance, each Google Cloud VM instance should be reviewed to decide whether IP forwarding is really needed.
  impact: |
    With IP forwarding enabled, VM instances can act as routers and receive traffic addressed to other destinations, potentially creating security risks if not properly configured and monitored.
  remediation: |
    Re-create your VM instances with IP forwarding disabled. Note that you cannot disable IP forwarding on an existing instance - you must create a new instance without the IP forwarding option.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/disable-ip-forwarding.html
    - https://cloud.google.com/vpc/docs/using-routes
  tags: cloud,devops,gcp,gcloud,compute,security,networking,ip-forwarding,gcp-cloud-config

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
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(canIpForward)"

    matchers:
      - type: word
        words:
          - '"canIpForward": true'

    extractors:
      - type: dsl
        dsl:
          - '"VM instance " + instanceName + " in zone " + zone + " of project " + projectId + " has IP forwarding enabled"'
# digest: 4a0a00473045022018552b2c39c97674f9ea1def9c2e218bd5a11e55f6b92a483d9dfc474375f2890221008434dd3e48c93627232b1acdefbd19b76d8f6e853fd79250e487b0d5064ea362:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-ip-forwarding-enabled-ip-forwarding-not-disabled-for-vm-instances.yaml`](../../pocs/2025/2025_gcloud-vm-ip-forwarding-enabled-ip-forwarding-not-disabled-for-vm-instances.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-ip-forwarding-enabled.yaml
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:070a74cc3fb663370961b8b46c476915
- https://stackoverflow.com/questions/45994148/google-cloud-vm-instance-how-to-turn-on-ip-forwarding
- https://serverfault.com/questions/887843/how-to-turn-on-ip-forwarding-for-interface-if-forwarding-rule-was-already-create
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/google/compute/ip-forwarding-disabled.md
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-12
- https://docs.cloud.google.com/vpc/docs/using-routes
- https://cloudanix.com/docs/gcp/audit/gcpcomputemonitoring/rules/ip_forwarding_disabled
- https://docs.datadoghq.com/security/default_rules/def-000-tqp/
