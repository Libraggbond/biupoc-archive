---
title: Apache Solr /api/schema-designer 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: apache
product: Apache Solr
published: '2023-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NtQWuqv4sq-W0V3CUg0OG6tJ1geRn1nye0jiRNGcKpigmwh3EHpGrzZGGppaFCjCrPobswF3FuteD_dZYw5tcByEClgVfF56lHOffm9GoVkhcA
references:
- https://stack.chaitin.com/vuldb/detail/4a5e84c6-45c1-47ad-8f88-74e6d8b8b008
- https://www.venustech.com.cn/new_type/aqtg/20240220/27040.html
- https://solr.apache.org/security.html
- https://medium.com/@tvvzvpb186/dont-panic-yet-breaking-down-the-latest-apache-solr-rce-vulnerability-207028a56369
- https://www.miggo.io/vulnerability-database/cve/CVE-2023-50292
- https://lists.apache.org/thread/jkfgxrjmpo9tqv8yqbnnbfbsorpncch4
- https://it.shanghaitech.edu.cn/2024/0223/c8406a1088188/page.htm
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-Solr-%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2023-27598.md
- https://avd.aliyun.com/detail?id=AVD-2023-1687472
- https://cn-sec.com/archives/2139715.html
---

# Apache Solr /api/schema-designer 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NtQWuqv4sq-W0V3CUg0OG6tJ1geRn1nye0jiRNGcKpigmwh3EHpGrzZGGppaFCjCrPobswF3FuteD_dZYw5tcByEClgVfF56lHOffm9GoVkhcA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Solr
- **收录日期**：2023-08-29
- **PoC 状态**：Not yet public

## 描述

当Apache Solr配置为集群模式（cloud mode）启动时，攻击者可以利用Schema Designer功能上传恶意配置文件，最终通过加载恶意的 jar 包实现远程代码执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/4a5e84c6-45c1-47ad-8f88-74e6d8b8b008
- https://www.venustech.com.cn/new_type/aqtg/20240220/27040.html
- https://solr.apache.org/security.html
- https://medium.com/@tvvzvpb186/dont-panic-yet-breaking-down-the-latest-apache-solr-rce-vulnerability-207028a56369
- https://www.miggo.io/vulnerability-database/cve/CVE-2023-50292
- https://lists.apache.org/thread/jkfgxrjmpo9tqv8yqbnnbfbsorpncch4
- https://it.shanghaitech.edu.cn/2024/0223/c8406a1088188/page.htm
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-Solr-%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2023-27598.md
- https://avd.aliyun.com/detail?id=AVD-2023-1687472
- https://cn-sec.com/archives/2139715.html
