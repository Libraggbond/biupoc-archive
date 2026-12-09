---
title: 'gcloud-vm-confidential-computing-disabled: VM Instance Confidential Computing Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-confidential-computing-disabled.yaml
biupoc_url: https://poc.biu.life/ti/4O1VgLw6VZ599du_zAuiiwpHCivE1nAL7HDH28WOaOp7016VOktFChxDHKbb3voNVR52MFcVMJDnBKYO3tEILINMlNg9aYUOIoj4BOcLJKVoxfhfZIdPwRNG9DaA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-confidential-computing-disabled.yaml
- https://docs.cloud.google.com/confidential-computing/confidential-vm/docs/verify-confidential-computing-enabled
- https://docs.datadoghq.com/security/default_rules/def-000-qpe/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L2.audit:ee0c7c020ea66086e1222a969c92e151
- https://cloud.google.com/security/products/confidential-computing
- https://docs.cloud.google.com/confidential-computing/confidential-vm/docs/confidential-vm-overview
- https://guides.spectralops.io/docs/d9_gcp_cry_09
---

# gcloud-vm-confidential-computing-disabled: VM Instance Confidential Computing Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4O1VgLw6VZ599du_zAuiiwpHCivE1nAL7HDH28WOaOp7016VOktFChxDHKbb3voNVR52MFcVMJDnBKYO3tEILINMlNg9aYUOIoj4BOcLJKVoxfhfZIdPwRNG9DaA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Confidential Computing security feature is enabled for your Google Cloud virtual machine (VM) instances in order to add protection to your sensitive data in use by keeping it encrypted in memory and using encryption keys that Google doesn't have access to. Confidential Computing is a breakthrough technology which encrypts data while it is being processed. This technology keeps data encrypted in memory, outside the CPU.

## PoC

```yaml
id: gcloud-vm-confidential-computing-disabled

info:
  name: VM Instance Confidential Computing Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Confidential Computing security feature is enabled for your Google Cloud virtual machine (VM) instances in order to add protection to your sensitive data in use by keeping it encrypted in memory and using encryption keys that Google doesn't have access to. Confidential Computing is a breakthrough technology which encrypts data while it is being processed. This technology keeps data encrypted in memory, outside the CPU.
  impact: |
    Without Confidential Computing enabled, sensitive data in memory is not encrypted during processing, potentially exposing it to unauthorized access from the infrastructure provider or malicious insiders.
  remediation: |
    Re-create your VM instances with Confidential Computing enabled. Note that enabling this feature requires compatible machine types (N2D series) and may change certain instance parameters if they were set to incompatible values.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/confidential-computing.html
    - https://cloud.google.com/compute/confidential-vm/docs/about-cvm
  tags: cloud,devops,gcp,gcloud,compute,security,confidential-computing,gcp-cloud-config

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
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(confidentialInstanceConfig.enableConfidentialCompute)" | jq '. // "false"'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"VM instance " + instanceName + " in zone " + zone + " of project " + projectId + " does not have Confidential Computing enabled"'
# digest: 490a0046304402204277652a6316b7c1ba855a955b9e21fe2c3dd502964cd78c573b9e99ceba64a802201bc5a857f61491a06437bab550c1b12f9b85c24b714d6f7207652a6c1fce3154:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-confidential-computing-disabled-vm-instance-confidential-computing-not-enabled.yaml`](../../pocs/2025/2025_gcloud-vm-confidential-computing-disabled-vm-instance-confidential-computing-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-confidential-computing-disabled.yaml
- https://docs.cloud.google.com/confidential-computing/confidential-vm/docs/verify-confidential-computing-enabled
- https://docs.datadoghq.com/security/default_rules/def-000-qpe/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L2.audit:ee0c7c020ea66086e1222a969c92e151
- https://cloud.google.com/security/products/confidential-computing
- https://docs.cloud.google.com/confidential-computing/confidential-vm/docs/confidential-vm-overview
- https://guides.spectralops.io/docs/d9_gcp_cry_09
