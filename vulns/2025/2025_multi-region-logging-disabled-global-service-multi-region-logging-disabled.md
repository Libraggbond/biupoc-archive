---
title: 'multi-region-logging-disabled: Global Service (Multi-Region) Logging - Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Global Service Multi Region
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/actiontrail/multi-region-logging-disabled.yaml
biupoc_url: https://poc.biu.life/ti/OR9hMnhIBXZ6Pa1zt0XpbzrUqAe9nDvi_EZJ1NlL_61qlv5FZp8KJk3pk6Rz2RL1pTHx8_bt334tW4aOxInGLFfPbtbzbdKFbgbE3VYF6uNosq19LCf3tA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://documentation.blackduck.com/bundle/coverity-docs/page/sigma-checkers/topics/checkers/multi_region_logging_disabled.html
- https://detectioninthe.cloud/ttps/defense_evasion/cloudtrail_disable_multi-region_logging/
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/receive-cloudtrail-log-files-from-multiple-regions.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-multi-region-trails.html
- https://tencentcloud.csdn.net/69ea890d54b52172bc6e7e5f.html
- https://documentation.blackduck.com/zh-CN/bundle/coverity-docs/page/sigma-checkers/topics/tables/sigma-software-issues-by-checker.html
---

# multi-region-logging-disabled: Global Service (Multi-Region) Logging - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OR9hMnhIBXZ6Pa1zt0XpbzrUqAe9nDvi_EZJ1NlL_61qlv5FZp8KJk3pk6Rz2RL1pTHx8_bt334tW4aOxInGLFfPbtbzbdKFbgbE3VYF6uNosq19LCf3tA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Global Service Multi Region
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Global Service (Multi-Region) Logging is disabled, preventing the collection and monitoring of logs across multiple regions. This lack of centralized logging increases the risk of undetected security incidents and operational issues.

## PoC

```yaml
id: multi-region-logging-disabled

info:
  name: Global Service (Multi-Region) Logging - Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    Global Service (Multi-Region) Logging is disabled, preventing the collection and monitoring of logs across multiple regions. This lack of centralized logging increases the risk of undetected security incidents and operational issues.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ActionTrail/enable-multi-region-trails.html
    - https://www.alibabacloud.com/help/en/actiontrail/product-overview/services-that-work-with-actiontrail
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,actiontrail

variables:
  region: "cn-hangzhou"

self-contained: true

code:
  - engine:
      - sh
      - bash

    source: |
      aliyun actiontrail DescribeTrails --region $region

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"TrailRegion": "All"'
        negative: true

      - type: word
        words:
          - '"Status": "Enable"'

    extractors:
      - type: dsl
        dsl:
          - '"ActionTrail for Global Service Multi-Region is Disabled "'
# digest: 4a0a0047304502200d2f4254879df34c1ea310e2004cbf0aeaecf7c33a55250b548ecd6647e58b0a022100e8d4c5c83d25132dc839a5035cff3ee4b21130b0801b9ecfaca6f3fe26b9ea08:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_multi-region-logging-disabled-global-service-multi-region-logging-disabled.yaml`](../../pocs/2025/2025_multi-region-logging-disabled-global-service-multi-region-logging-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/actiontrail/multi-region-logging-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://documentation.blackduck.com/bundle/coverity-docs/page/sigma-checkers/topics/checkers/multi_region_logging_disabled.html
- https://detectioninthe.cloud/ttps/defense_evasion/cloudtrail_disable_multi-region_logging/
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/receive-cloudtrail-log-files-from-multiple-regions.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-multi-region-trails.html
- https://tencentcloud.csdn.net/69ea890d54b52172bc6e7e5f.html
- https://documentation.blackduck.com/zh-CN/bundle/coverity-docs/page/sigma-checkers/topics/tables/sigma-software-issues-by-checker.html
