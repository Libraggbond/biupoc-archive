---
title: 'os-patches-outdated: OS Patches - Outdated'
cve: ''
severity: 中危
type: ''
vendor: ''
product: OS Patches
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ecs/os-patches-outdated.yaml
biupoc_url: https://poc.biu.life/ti/NXdUivj4jW_TNcilY9e7jSbampYonHZorNrkNfiSCoI0BPyv2xEYmxQjT74iOKzceJjXIb-NguI
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ecs/os-patches-outdated.yaml
- https://tencentcloud.csdn.net/69ea890d54b52172bc6e7e5f.html
---

# os-patches-outdated: OS Patches - Outdated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NXdUivj4jW_TNcilY9e7jSbampYonHZorNrkNfiSCoI0BPyv2xEYmxQjT74iOKzceJjXIb-NguI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：OS Patches
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the latest OS patches for ECS virtual machines (VM) instances are applied in order to mitigate security vulnerabilities and ensure optimal performance and stability.

## PoC

```yaml
id: os-patches-outdated

info:
  name: OS Patches - Outdated
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that the latest OS patches for ECS virtual machines (VM) instances are applied in order to mitigate security vulnerabilities and ensure optimal performance and stability.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ECS/apply-latest-os-patches.html
    - https://www.alibabacloud.com/help/en/security-center/user-guide/fix-software-vulnerabilities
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
      aliyun sas DescribeVulList --Type cve --region $region

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"RaspStatus":'
          - '"Type":'
        condition: and

      - type: word
        words:
          - '"TotalCount": 0'
          - '"VulRecords":'
        condition: and
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '" OS Patches are Outdated "'
# digest: 490a004630440220075d428a4f7bf677cfb89468182e7f1e917c233bd6df02a9df3e0bc705434aa502204af7cc4cfcff4b1cbdb9b876b678b263a1486cbb328c2045cd209970f6221e3a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_os-patches-outdated-os-patches-outdated.yaml`](../../pocs/2025/2025_os-patches-outdated-os-patches-outdated.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ecs/os-patches-outdated.yaml
- https://tencentcloud.csdn.net/69ea890d54b52172bc6e7e5f.html
