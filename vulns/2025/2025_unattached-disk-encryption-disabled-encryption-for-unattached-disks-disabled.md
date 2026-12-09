---
title: 'unattached-disk-encryption-disabled: Encryption for Unattached Disks - Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: unattached disk encryption disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ecs/unattached-disk-encryption-disabled.yaml
biupoc_url: https://poc.biu.life/ti/yvWweILTttXLMd9L-CKk_LnM0spV-j3suTUBSj0-oDE5hbvInC2PofyWgnNEDODTgyoSlgH1kwWynBOwRZle-1U3XGIixMlFq7AGhj99e0k
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-windows
- https://www.binadox.com/blog/binadox-article-enable-encryption-for-unattached-disk-volumes/
- https://support.icompaas.com/support/solutions/articles/62000234784-ensure-that-unattached-disks-are-encrypted-with-customer-managed-key-cmk-
- https://github.com/Azure/azure-policy/blob/master/built-in-policies/policyDefinitions/Compute/UnattachedDisk_Encryption_Audit.json
---

# unattached-disk-encryption-disabled: Encryption for Unattached Disks - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yvWweILTttXLMd9L-CKk_LnM0spV-j3suTUBSj0-oDE5hbvInC2PofyWgnNEDODTgyoSlgH1kwWynBOwRZle-1U3XGIixMlFq7AGhj99e0k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：unattached disk encryption disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unencrypted unattached disks in Alibaba Cloud pose a risk of data exposure if accessed by unauthorized users. Enabling encryption ensures the security of sensitive data at rest.

## PoC

```yaml
id: unattached-disk-encryption-disabled

info:
  name: Encryption for Unattached Disks - Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    Unencrypted unattached disks in Alibaba Cloud pose a risk of data exposure if accessed by unauthorized users. Enabling encryption ensures the security of sensitive data at rest.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ECS/encrypt-unattached-disks.html
    - https://www.alibabacloud.com/help/en/ecs/user-guide/encrypt-a-data-disk
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,ecs

variables:
  region: "cn-hangzhou"

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun ecs DescribeDisks --Status Available --region $region

    matchers:
      - type: word
        words:
          - '"Encrypted": false'

    extractors:
      - type: dsl
        dsl:
          - '" Encryption for Unattached Disks is Disabled "'
# digest: 4a0a00473045022100e3f1eb9d2f25397e2c3f9b1fc03ff807b1f188d0168bd3bb3f37314a23a68d6f02200a78f4cbcbf9c402d5e827134acfe497858577368c7c4ee8792fd1cd97198c32:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unattached-disk-encryption-disabled-encryption-for-unattached-disks-disabled.yaml`](../../pocs/2025/2025_unattached-disk-encryption-disabled-encryption-for-unattached-disks-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ecs/unattached-disk-encryption-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-windows
- https://www.binadox.com/blog/binadox-article-enable-encryption-for-unattached-disk-volumes/
- https://support.icompaas.com/support/solutions/articles/62000234784-ensure-that-unattached-disks-are-encrypted-with-customer-managed-key-cmk-
- https://github.com/Azure/azure-policy/blob/master/built-in-policies/policyDefinitions/Compute/UnattachedDisk_Encryption_Audit.json
