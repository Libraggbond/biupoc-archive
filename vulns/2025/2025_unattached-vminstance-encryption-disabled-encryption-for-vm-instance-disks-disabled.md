---
title: 'unattached-vminstance-encryption-disabled: Encryption for VM Instance Disks - Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: VM Instance Disks
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ecs/unattached-vminstance-encryption-disabled.yaml
biupoc_url: https://poc.biu.life/ti/2NtrBmeCqH0kcPhL6e7FIbOhOkPkU07RzpzhwxrEIpHx-wUBZEnm_HhfjGiCwBjo6VDFL8cSFRzt3FVIo6NafaEgBQVw2Tc1YTDs9umpBhRHHWe_FJrcFFl-F64
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.binadox.com/blog/binadox-article-enable-encryption-for-unattached-disk-volumes/
- https://avd.aquasec.com/misconfig/azure/virtual-machines/unattached-disk-volumes-with-default-encryption/
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-windows
- https://cloud-kb.sentinelone.com/disk-volumes-byok-encryption-disabled
---

# unattached-vminstance-encryption-disabled: Encryption for VM Instance Disks - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2NtrBmeCqH0kcPhL6e7FIbOhOkPkU07RzpzhwxrEIpHx-wUBZEnm_HhfjGiCwBjo6VDFL8cSFRzt3FVIo6NafaEgBQVw2Tc1YTDs9umpBhRHHWe_FJrcFFl-F64) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：VM Instance Disks
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The encryption for VM instance disks in Alibaba Cloud is currently disabled. This means that the data stored on these disks is not automatically encrypted for enhanced security.

## PoC

```yaml
id: unattached-vminstance-encryption-disabled

info:
  name: Encryption for VM Instance Disks - Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    The encryption for VM instance disks in Alibaba Cloud is currently disabled. This means that the data stored on these disks is not automatically encrypted for enhanced security.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ECS/encrypt-vm-instance-disks.html
    - https://www.alibabacloud.com/help/en/ecs/user-guide/encrypt-a-system-disk
    - https://www.alibabacloud.com/help/en/ecs/user-guide/encrypt-a-data-disk
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,ecs

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for(let InstanceId of iterate(template.instanceid)){
    set("instanceid", InstanceId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun ecs DescribeDisks --region $region

    extractors:
      - type: json
        name: instanceid
        internal: true
        json:
          - '.Disks.Disk[].InstanceId'

  - engine:
      - sh
      - bash

    source: |
      aliyun ecs DescribeDisks --InstanceId $instanceid --region $region

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"Encrypted": false'

      - type: word
        words:
          - '"InstanceId": ""'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'instanceid + " Encryption for VM Instance Disks is Disabled"'
# digest: 490a00463044022065fc7c09f5a02fdbe644ceaf7fa05f05cc3ef357da65955c28917e0e7f18911c02205ff663b81f41ec4df06ecdaf43243c0b903c4971aca650730e6d51c918037c11:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unattached-vminstance-encryption-disabled-encryption-for-vm-instance-disks-disabled.yaml`](../../pocs/2025/2025_unattached-vminstance-encryption-disabled-encryption-for-vm-instance-disks-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ecs/unattached-vminstance-encryption-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.binadox.com/blog/binadox-article-enable-encryption-for-unattached-disk-volumes/
- https://avd.aquasec.com/misconfig/azure/virtual-machines/unattached-disk-volumes-with-default-encryption/
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-windows
- https://cloud-kb.sentinelone.com/disk-volumes-byok-encryption-disabled
