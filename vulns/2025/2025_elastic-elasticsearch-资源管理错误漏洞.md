---
title: Elastic Elasticsearch 资源管理错误漏洞
cve: ''
severity: 中危
type: 其他
vendor: elasticsearch
product: Elasticsearch
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xvUDhwDRtTa78tFSYANwQe_dNOWvP8UkVLjH4XP4T9Ccd_EtSCaLY1-PA1oS_h-8UrRs6xzFZVrbbQORMa5DQ3swSCY
references:
- https://www.yisu.com/cve/22552.html
- http://zone.ci/vulns/ys/336944.html
- https://stack.chaitin.com/vuldb/detail/024ec46a-0213-432b-b351-a9f2ccd2812a
- https://github.com/advisories/GHSA-2cqf-6xv9-f22w
- https://www.sentinelone.com/vulnerability-database/cve-2023-31418/
- https://cve.imfht.com/detail/CVE-2024-52980
- https://cve.imfht.com/detail/CVE-2021-22132
- https://avd.aliyun.com/detail?id=AVD-2024-23450
- https://www.cnvd.org.cn/patchInfo/show/232003
- https://discuss.elastic.co/t/elasticsearch-7-17-25-and-8-16-0-security-update-esa-2024-40/377709
---

# Elastic Elasticsearch 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xvUDhwDRtTa78tFSYANwQe_dNOWvP8UkVLjH4XP4T9Ccd_EtSCaLY1-PA1oS_h-8UrRs6xzFZVrbbQORMa5DQ3swSCY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Elasticsearch
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

Elastic Elasticsearch是荷兰Elastic公司的一个基于Lucene库的搜索引擎。 Elastic Elasticsearch 7.17.0版本至8.15.0版本存在资源管理错误漏洞，该漏洞源于处理innerForbidCircularReferences函数存在递归缺陷，可能导致节点崩溃。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.yisu.com/cve/22552.html
- http://zone.ci/vulns/ys/336944.html
- https://stack.chaitin.com/vuldb/detail/024ec46a-0213-432b-b351-a9f2ccd2812a
- https://github.com/advisories/GHSA-2cqf-6xv9-f22w
- https://www.sentinelone.com/vulnerability-database/cve-2023-31418/
- https://cve.imfht.com/detail/CVE-2024-52980
- https://cve.imfht.com/detail/CVE-2021-22132
- https://avd.aliyun.com/detail?id=AVD-2024-23450
- https://www.cnvd.org.cn/patchInfo/show/232003
- https://discuss.elastic.co/t/elasticsearch-7-17-25-and-8-16-0-security-update-esa-2024-40/377709
