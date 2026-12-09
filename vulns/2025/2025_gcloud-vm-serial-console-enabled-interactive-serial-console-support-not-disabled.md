---
title: 'gcloud-vm-serial-console-enabled: Interactive Serial Console Support Not Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-serial-console-enabled.yaml
biupoc_url: https://poc.biu.life/ti/eFnG7vdaZ_73LITRuJ5-82zXERndrgvZA3Vw-Nh7K5ynonVjG90Zm22DWZkZSRHcjMHqVwtDLJa-1yWsa8XCmhnSE0xjYPiFKw9Jri4j30ddrh8Pain4JwQx9pnDkk0
references:
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshooting-using-serial-console
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:6bc85f926df3f8f2c6115ae654376bb5
- https://serverfault.com/questions/1016400/how-to-access-google-cloud-vm-console-to-enable-ssh
- https://stackoverflow.com/questions/33400760/google-compute-engine-vm-serial-console-access
- https://github.com/hashicorp/policy-library-gcp-compute-terraform/blob/main/docs/policies/enable-connecting-to-serial-ports-is-not-enabled-for-vm-instance.md
- https://cloudanix.com/docs/gcp/audit/gcpcomputemonitoring/rules/serial_ports_disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-11
- https://medium.com/google-cloud/troubleshoot-vm-with-serial-console-access-in-google-cloud-18d39700f738
---

# gcloud-vm-serial-console-enabled: Interactive Serial Console Support Not Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eFnG7vdaZ_73LITRuJ5-82zXERndrgvZA3Vw-Nh7K5ynonVjG90Zm22DWZkZSRHcjMHqVwtDLJa-1yWsa8XCmhnSE0xjYPiFKw9Jri4j30ddrh8Pain4JwQx9pnDkk0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "Enable connecting to serial ports" configuration setting is disabled for all your production Google Compute Engine instances. The interactive serial console does not support IP-based access restrictions such as IP address whitelists. If enabled, clients can attempt to connect to your instance from any IP address if they know the username, SSH key, project ID, instance name and zone.

## PoC

```yaml
id: gcloud-vm-serial-console-enabled

info:
  name: Interactive Serial Console Support Not Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that "Enable connecting to serial ports" configuration setting is disabled for all your production Google Compute Engine instances. The interactive serial console does not support IP-based access restrictions such as IP address whitelists. If enabled, clients can attempt to connect to your instance from any IP address if they know the username, SSH key, project ID, instance name and zone.
  impact: |
    With interactive serial console enabled, instances are accessible from any IP address without IP-based restrictions, potentially allowing unauthorized access if credentials are compromised.
  remediation: |
    Disable interactive serial console support by setting the "serial-port-enable" metadata key to "false" for your VM instances to prevent unauthorized access through serial ports.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/disable-interactive-serial-console-support.html
    - https://cloud.google.com/compute/docs/instances/interacting-with-serial-console
  tags: cloud,devops,gcp,gcloud,compute,security,serial-console,gcp-cloud-config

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
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(metadata.items)"

    matchers:
      - type: word
        words:
          - '"key": "serial-port-enable"'
          - '"value": "true"'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - '"VM instance " + instanceName + " in zone " + zone + " of project " + projectId + " has interactive serial console support enabled"'
# digest: 4b0a00483046022100e9419a3b3eb34b0993182ba41d9f102dc5dc71deac6da1ca0fbacb8452f36d76022100a1ba187dfcc9ee232c5449dc426408f947d4f4c6413d9aa429dd990a2df65649:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-serial-console-enabled-interactive-serial-console-support-not-disabled.yaml`](../../pocs/2025/2025_gcloud-vm-serial-console-enabled-interactive-serial-console-support-not-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-serial-console-enabled.yaml
- https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshooting-using-serial-console
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:6bc85f926df3f8f2c6115ae654376bb5
- https://serverfault.com/questions/1016400/how-to-access-google-cloud-vm-console-to-enable-ssh
- https://stackoverflow.com/questions/33400760/google-compute-engine-vm-serial-console-access
- https://github.com/hashicorp/policy-library-gcp-compute-terraform/blob/main/docs/policies/enable-connecting-to-serial-ports-is-not-enabled-for-vm-instance.md
- https://cloudanix.com/docs/gcp/audit/gcpcomputemonitoring/rules/serial_ports_disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-11
- https://medium.com/google-cloud/troubleshoot-vm-with-serial-console-access-in-google-cloud-18d39700f738
