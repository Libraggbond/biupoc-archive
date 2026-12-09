---
title: 'gcloud-vm-disk-csek-disabled: VM Disk Encryption with Customer-Supplied Keys Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-disk-csek-disabled.yaml
biupoc_url: https://poc.biu.life/ti/5V9MqSSubm58n1mP48KWFMR6Qr41HpuXlJFV263B584NCgGaTQyk7i8D-nYtu0QHzN5Z3Bcnv4vGs1cR1T9WH0hyMZe4Qsue0DEjEHYIJ631pncTEl7c_b4z0IrFOwUFZXdfKQ
references:
- https://docs.cloud.google.com/compute/docs/disks/customer-supplied-encryption
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-encryption-with-csek.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-x
- https://orca.security/resources/blog/vm-disk-without-customer-supplied-encryption-key/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L2.audit:f7f104fe142e5860598716988431a34d
- https://aquasecurity.github.io/tfsec/v1.0.0-rc.8/checks/google/compute/vm-disk-encryption-customer-key/
- https://guides.spectralops.io/docs/d9_gcp_cry_01
- https://cve.imfht.com/poc_detail/e00a98e4e03f155e6b1ce5426e6f80447a0230a6
---

# gcloud-vm-disk-csek-disabled: VM Disk Encryption with Customer-Supplied Keys Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5V9MqSSubm58n1mP48KWFMR6Qr41HpuXlJFV263B584NCgGaTQyk7i8D-nYtu0QHzN5Z3Bcnv4vGs1cR1T9WH0hyMZe4Qsue0DEjEHYIJ631pncTEl7c_b4z0IrFOwUFZXdfKQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the disks attached to your production Google Compute Engine instances are encrypted with Customer-Supplied Encryption Keys (CSEKs) in order to have complete control over the data-at-rest encryption and decryption process, and meet strict compliance requirements.

## PoC

```yaml
id: gcloud-vm-disk-csek-disabled

info:
  name: VM Disk Encryption with Customer-Supplied Keys Disabled
  author: princechaddha
  severity: high
  description: |
    Ensure that the disks attached to your production Google Compute Engine instances are encrypted with Customer-Supplied Encryption Keys (CSEKs) in order to have complete control over the data-at-rest encryption and decryption process, and meet strict compliance requirements.
  impact: |
    Without CSEK encryption, you have limited control over the encryption process of your VM disk data, which may not meet strict compliance requirements for sensitive data protection.
  remediation: |
    Enable Customer-Supplied Encryption Keys (CSEKs) for your VM disks by providing a valid encryption key during disk creation or instance launch. The key must be a 256-bit string encoded in RFC 4648 base64 format.
  reference:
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
      gcloud compute disks describe $diskName --zone $zone --project $projectId --format="json(diskEncryptionKey)" | jq '.sha256 // "null"'

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Disk " + diskName + " attached to instance " + instanceName + " in zone " + zone + " of project " + projectId + " has Customer-Supplied Encryption Keys (CSEKs) disabled"'
# digest: 4a0a00473045022100b1774214ffe546cbc3f15390fb79136ed54e41c9f30c6e8c63f4fc4dc28ec9c702205e495b43e7ab875bdc3bcb28febb063991bdb3f692b4d1f73644a87c946aec5b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-disk-csek-disabled-vm-disk-encryption-with-customer-supplied-keys-disabled.yaml`](../../pocs/2025/2025_gcloud-vm-disk-csek-disabled-vm-disk-encryption-with-customer-supplied-keys-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-disk-csek-disabled.yaml
- https://docs.cloud.google.com/compute/docs/disks/customer-supplied-encryption
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-encryption-with-csek.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-gcp-general-x
- https://orca.security/resources/blog/vm-disk-without-customer-supplied-encryption-key/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L2.audit:f7f104fe142e5860598716988431a34d
- https://aquasecurity.github.io/tfsec/v1.0.0-rc.8/checks/google/compute/vm-disk-encryption-customer-key/
- https://guides.spectralops.io/docs/d9_gcp_cry_01
- https://cve.imfht.com/poc_detail/e00a98e4e03f155e6b1ce5426e6f80447a0230a6
