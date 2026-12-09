---
title: 'gcloud-vm-disk-cmk-not-enabled: Virtual Machine Disk Encryption with Customer-Managed Keys Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud-vm-disk-cmk-not-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-disk-cmk-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/1EtQ8TdXBMU8G0EwWjaBHiF74TOZTWo_0nyEj4xhfWml4k6cPqYm2mle2tit1oeN4nCrjXTMhFffJdRr2FJk9zP9fqYWpiUss-29uKKC2zY61LYlZNBYsSm2o6yXackwJfLItRLHxbUsK2TYMegw3ary5g
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-vm-disk-encryption-with-cmks.html
- https://cve.imfht.com/poc_detail/fbebbb074993fef96d1d4a6ebe1e55f3f9322bda?lang=en
- https://cve.imfht.com/poc_detail/fbebbb074993fef96d1d4a6ebe1e55f3f9322bda
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/compute/docs/disks/customer-supplied-encryption
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-x
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/using-cmek
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/compute/vm-disk-encryption-customer-key/
---

# gcloud-vm-disk-cmk-not-enabled: Virtual Machine Disk Encryption with Customer-Managed Keys Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1EtQ8TdXBMU8G0EwWjaBHiF74TOZTWo_0nyEj4xhfWml4k6cPqYm2mle2tit1oeN4nCrjXTMhFffJdRr2FJk9zP9fqYWpiUss-29uKKC2zY61LYlZNBYsSm2o6yXackwJfLItRLHxbUsK2TYMegw3ary5g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-vm-disk-cmk-not-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the persistent disks attached to your Google Compute Engine instances are encrypted with Customer-Managed Keys (CMKs) in order to have a fine control over your sensitive data encryption and decryption process. You can create and manage your own Customer-Managed Keys (CMKs) with Cloud Key Management Service (Cloud KMS). Cloud KMS provides secure and efficient encryption key management, controlled key rotation, and revocation mechanisms.

## PoC

```yaml
id: gcloud-vm-disk-cmk-not-enabled

info:
  name: Virtual Machine Disk Encryption with Customer-Managed Keys Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that the persistent disks attached to your Google Compute Engine instances are encrypted with Customer-Managed Keys (CMKs) in order to have a fine control over your sensitive data encryption and decryption process. You can create and manage your own Customer-Managed Keys (CMKs) with Cloud Key Management Service (Cloud KMS). Cloud KMS provides secure and efficient encryption key management, controlled key rotation, and revocation mechanisms.
  impact: |
    Without CMK encryption, you have limited control over the encryption keys used to protect your VM disk data, potentially exposing sensitive information to unauthorized access.
  remediation: |
    Configure your Compute Engine persistent disks to use Customer-Managed Keys (CMKs) for encryption by specifying a Cloud KMS key during disk creation or by updating existing disks.
  reference:
    - https://cloud.google.com/compute/docs/disks/customer-managed-encryption
  tags: cloud,devops,gcp,gcloud,compute,encryption,cmk,security,gcp-cloud-config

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
      gcloud compute disks describe $diskName --zone $zone --project $projectId --format="json(diskEncryptionKey.kmsKeyName)" | jq '. // "null"'

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Disk " + diskName + " attached to instance " + instanceName + " in zone " + zone + " of project " + projectId + " is not encrypted with a Customer-Managed Key (CMK)"'
# digest: 4a0a00473045022100d7cb21540269edd4582afb6f1dcf363463e4568e14154ec5c1fcb0877cd58a2a022005ee32cf0459ad463e162bcc6293991b6bb9dc9d1177233733f6d6f4c41b64cd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-disk-cmk-not-enabled-virtual-machine-disk-encryption-with-customer-managed-keys.yaml`](../../pocs/2025/2025_gcloud-vm-disk-cmk-not-enabled-virtual-machine-disk-encryption-with-customer-managed-keys.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-disk-cmk-not-enabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-vm-disk-encryption-with-cmks.html
- https://cve.imfht.com/poc_detail/fbebbb074993fef96d1d4a6ebe1e55f3f9322bda?lang=en
- https://cve.imfht.com/poc_detail/fbebbb074993fef96d1d4a6ebe1e55f3f9322bda
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/compute/docs/disks/customer-supplied-encryption
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-x
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/using-cmek
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/compute/vm-disk-encryption-customer-key/
