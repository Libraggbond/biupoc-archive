---
title: 'gcloud-vm-disk-csek-not-enabled: Virtual Machine Disk Encryption with Customer-Supplied Keys Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud vm disk csek not enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-disk-csek-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/8-mALPjGwvAhD3mRf4C7eqHvnMSDDx0q6xeuGsfizt4mSu893ileP_OSdEnYSxqWhscdg3X8cBCo0D_HO9nzmFrQjuwf5L7uQOwHUWyAh8FMhbQ5_LbPzg-xj6c_bVHSoJ6xTBQ6gbwVelHzFTNMrY7mOA
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-encryption-with-csek.html
- https://docs.cloud.google.com/compute/docs/disks/customer-supplied-encryption
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-x
- https://orca.security/resources/blog/vm-disk-without-customer-supplied-encryption-key/
- https://thalesdocs.com/gphsm/integrations/guides/google_cloud_platform/index.html
- https://github.com/hashicorp/policy-library-gcp-compute-terraform/blob/main/docs/policies/ensure-vm-disks-for-critical-vms-are-encrypted-with-customer-supplied-encryption-keys.md
- https://registry.terraform.io/policies/hashicorp/gcp-compute-terraform/latest/policy/ensure-vm-disks-for-critical-vms-are-encrypted-with-customer-supplied-encryption-keys
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L2.audit:f7f104fe142e5860598716988431a34d
- https://guides.spectralops.io/docs/d9_gcp_cry_01
- https://docs.cloud.google.com/docs/security/encryption/customer-supplied-encryption-keys
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/compute/vm-disk-encryption-customer-key/
---

# gcloud-vm-disk-csek-not-enabled: Virtual Machine Disk Encryption with Customer-Supplied Keys Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8-mALPjGwvAhD3mRf4C7eqHvnMSDDx0q6xeuGsfizt4mSu893ileP_OSdEnYSxqWhscdg3X8cBCo0D_HO9nzmFrQjuwf5L7uQOwHUWyAh8FMhbQ5_LbPzg-xj6c_bVHSoJ6xTBQ6gbwVelHzFTNMrY7mOA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud vm disk csek not enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the disks attached to your production Google Compute Engine instances are encrypted with Customer-Supplied Encryption Keys (CSEKs) in order to have complete control over the data-at-rest encryption and decryption process. CSEKs allow you to provide your own encryption keys that Google Compute Engine uses to protect the Google-generated keys used to encrypt and decrypt your instance data.

## PoC

```yaml
id: gcloud-vm-disk-csek-not-enabled

info:
  name: Virtual Machine Disk Encryption with Customer-Supplied Keys Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that the disks attached to your production Google Compute Engine instances are encrypted with Customer-Supplied Encryption Keys (CSEKs) in order to have complete control over the data-at-rest encryption and decryption process. CSEKs allow you to provide your own encryption keys that Google Compute Engine uses to protect the Google-generated keys used to encrypt and decrypt your instance data.
  impact: |
    Without CSEK encryption, you have limited control over the encryption process of your VM disk data. Google Compute Engine service manages the encryption keys, which may not meet strict compliance requirements for sensitive data.
  remediation: |
    Re-create your VM instances with Customer-Supplied Encryption Keys (CSEKs) by providing a 256-bit string encoded in RFC 4648 standard base64 during instance creation. Note that Compute Engine does not store your CSEKs on its servers and cannot access your protected data unless you provide the required key.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/enable-encryption-with-csek.html
    - https://cloud.google.com/compute/docs/disks/customer-supplied-encryption
  tags: cloud,devops,gcp,gcloud,compute,encryption,csek,security,gcp-cloud-config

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
      for(let disk of iterate(template.disks)){
        set("diskName", disk)
        code(4)
      }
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
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(disks[].deviceName)"

    extractors:
      - type: json
        name: disks
        internal: true
        json:
          - '.disks[].deviceName'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute disks describe $diskName --zone $zone --project $projectId --format="json(diskEncryptionKey.sha256)" | jq '. // "null"'

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Disk " + diskName + " attached to instance " + instanceName + " in zone " + zone + " of project " + projectId + " is not encrypted with a Customer-Supplied Encryption Key (CSEK)"'
# digest: 4b0a00483046022100c2ddf98deb81b73823578ad0f0b7a5cdcb19b78a9b724b0a8fda299bff5a09b2022100aa01c142410c386168a489b065a27d1e0b089bde93147ac022b6bbb88de194a5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-disk-csek-not-enabled-virtual-machine-disk-encryption-with-customer-supplied-key.yaml`](../../pocs/2025/2025_gcloud-vm-disk-csek-not-enabled-virtual-machine-disk-encryption-with-customer-supplied-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-disk-csek-not-enabled.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-encryption-with-csek.html
- https://docs.cloud.google.com/compute/docs/disks/customer-supplied-encryption
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-x
- https://orca.security/resources/blog/vm-disk-without-customer-supplied-encryption-key/
- https://thalesdocs.com/gphsm/integrations/guides/google_cloud_platform/index.html
- https://github.com/hashicorp/policy-library-gcp-compute-terraform/blob/main/docs/policies/ensure-vm-disks-for-critical-vms-are-encrypted-with-customer-supplied-encryption-keys.md
- https://registry.terraform.io/policies/hashicorp/gcp-compute-terraform/latest/policy/ensure-vm-disks-for-critical-vms-are-encrypted-with-customer-supplied-encryption-keys
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L2.audit:f7f104fe142e5860598716988431a34d
- https://guides.spectralops.io/docs/d9_gcp_cry_01
- https://docs.cloud.google.com/docs/security/encryption/customer-supplied-encryption-keys
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/compute/vm-disk-encryption-customer-key/
