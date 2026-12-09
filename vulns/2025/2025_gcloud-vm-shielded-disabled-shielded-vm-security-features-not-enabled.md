---
title: 'gcloud-vm-shielded-disabled: Shielded VM Security Features Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-vm-shielded-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-shielded-disabled.yaml
biupoc_url: https://poc.biu.life/ti/xXaFv9bPCaIaOoWQVGcO7pYwWT9tiDSlos0Unpqo5bLTqWWmMlZrMwKEplfUR9CQnmNc9AhjRFdjmVR7lFT-9ShkRgbhUgMwr12SnuipvTpoZWI82nc
references:
- https://docs.cloud.google.com/compute/shielded-vm/docs/modifying-shielded-vm
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-y
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-shielded-vm.html
- https://cloud.google.com/security/products/shielded-vm
- https://docs.cloud.google.com/compute/shielded-vm/docs/shielded-vm
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-shielded-vm-options-to-protect-against-rootkits-on-compute-engine/view
- https://cyscale.com/blog/securing-google-cloud-compute-shielded-vm/
- https://documentation.blackduck.com/bundle/coverity-docs/page/sigma-checkers/topics/checkers/shielded_vm_disabled.html
---

# gcloud-vm-shielded-disabled: Shielded VM Security Features Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xXaFv9bPCaIaOoWQVGcO7pYwWT9tiDSlos0Unpqo5bLTqWWmMlZrMwKEplfUR9CQnmNc9AhjRFdjmVR7lFT-9ShkRgbhUgMwr12SnuipvTpoZWI82nc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-vm-shielded-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Compute Engine instances are configured to use Shielded VM security feature for protection against rootkits and bootkits. Google Compute Engine service can enable 3 advanced security components for Shielded VM instances:- Virtual Trusted Platform Module (vTPM) - validates the guest virtual machine pre-boot and boot integrity, and provides key generation and protection- Integrity Monitoring - lets you monitor and verify the runtime boot integrity using Google Cloud Operations reports- Secure boot - protects your VM instances against boot-level and kernel-level malware and rootkits

## PoC

```yaml
id: gcloud-vm-shielded-disabled

info:
  name: Shielded VM Security Features Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Compute Engine instances are configured to use Shielded VM security feature for protection against rootkits and bootkits. Google Compute Engine service can enable 3 advanced security components for Shielded VM instances:
    - Virtual Trusted Platform Module (vTPM) - validates the guest virtual machine pre-boot and boot integrity, and provides key generation and protection
    - Integrity Monitoring - lets you monitor and verify the runtime boot integrity using Google Cloud Operations reports
    - Secure boot - protects your VM instances against boot-level and kernel-level malware and rootkits
  impact: |
    Without Shielded VM features enabled, your VM instances are more vulnerable to rootkits, bootkits, and other advanced threats that can compromise the boot integrity and security of your instances.
  remediation: |
    Enable Shielded VM security features (vTPM and Integrity Monitoring) for your VM instances. Note that enabling Secure Boot is optional and should only be done if you don't use custom or unsigned drivers, as it may prevent the VM from booting.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/enable-shielded-vm.html
    - https://cloud.google.com/compute/docs/instances/modifying-shielded-vm
  tags: cloud,devops,gcp,gcloud,compute,security,shielded-vm,gcp-cloud-config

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
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(shieldedInstanceConfig.enableVtpm,shieldedInstanceConfig.enableIntegrityMonitoring)"

    matchers:
      - type: word
        words:
          - '"enableIntegrityMonitoring": false'
          - '"enableVtpm": false'
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"VM instance " + instanceName + " in zone " + zone + " of project " + projectId + " does not have Shielded VM features (vTPM and Integrity Monitoring) fully enabled"'
# digest: 4a0a0047304502205114fef80e8676d8b3c29ebb922cae352a49b98ddf9419fa115c5a7096e1b0f3022100cbf2503043e325b0ef9da5194e0d295a109583a0dbee38ecbdd75e48ae2f3b07:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-shielded-disabled-shielded-vm-security-features-not-enabled.yaml`](../../pocs/2025/2025_gcloud-vm-shielded-disabled-shielded-vm-security-features-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-shielded-disabled.yaml
- https://docs.cloud.google.com/compute/shielded-vm/docs/modifying-shielded-vm
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-y
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-shielded-vm.html
- https://cloud.google.com/security/products/shielded-vm
- https://docs.cloud.google.com/compute/shielded-vm/docs/shielded-vm
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-shielded-vm-options-to-protect-against-rootkits-on-compute-engine/view
- https://cyscale.com/blog/securing-google-cloud-compute-shielded-vm/
- https://documentation.blackduck.com/bundle/coverity-docs/page/sigma-checkers/topics/checkers/shielded_vm_disabled.html
