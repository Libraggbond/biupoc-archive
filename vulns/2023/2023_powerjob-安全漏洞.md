---
title: PowerJob 安全漏洞
cve: ''
severity: 严重
type: 其他
vendor: powerjob
product: PowerJob
published: '2023-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zLxk845NLyJxNULH7iQtUH94pMgJT_2KHrLOcXohD7OJ5b0QaXQs-ifh1-ObRw
references:
- https://avd.aliyun.com/detail?id=AVD-2024-44546
- https://zhuanlan.zhihu.com/p/651289122
- https://github.com/PowerJob/PowerJob/issues/1151
- https://blog.csdn.net/salt9/article/details/151807993
- https://developer.aliyun.com/article/1338567
- https://github.com/PowerJob/PowerJob/issues/1050
- https://bbs.ichunqiu.com/thread-63563-1-1.html
- https://juejin.cn/post/7269804078690304055
- https://stack.chaitin.com/poc/detail/3208
- https://zhi.oscs1024.com/4505.html
- https://cloud.baidu.com/article/3257457
- https://zone.ci/aliyun/ali_highrisk/303488.html
- https://www.cnvd.org.cn/patchInfo/show/345106
- https://blog.csdn.net/afeng12345678/article/details/132028042
- https://cn-sec.com/archives/1835985.html
- https://github.com/PowerJob/PowerJob/issues/1167
- https://app.opencve.io/cve/?vendor=powerjob
- https://nvd.nist.gov/vuln/detail/CVE-2025-14518
- https://www.sentinelone.com/vulnerability-database/cve-2025-11581/
- https://www.sentinelone.com/vulnerability-database/cve-2026-5736/
---

# PowerJob 安全漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zLxk845NLyJxNULH7iQtUH94pMgJT_2KHrLOcXohD7OJ5b0QaXQs-ifh1-ObRw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：PowerJob
- **收录日期**：2023-08-02
- **PoC 状态**：Not yet public

## 描述

PowerJob是一个开源分布式计算和作业调度框架，它允许开发人员在自己的应用程序中轻松调度任务。 PowerJob 4.3.3版本存在安全漏洞，该漏洞源于参数instanceId存在远程命令执行（RCE）漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-44546
- https://zhuanlan.zhihu.com/p/651289122
- https://github.com/PowerJob/PowerJob/issues/1151
- https://blog.csdn.net/salt9/article/details/151807993
- https://developer.aliyun.com/article/1338567
- https://github.com/PowerJob/PowerJob/issues/1050
- https://bbs.ichunqiu.com/thread-63563-1-1.html
- https://juejin.cn/post/7269804078690304055
- https://stack.chaitin.com/poc/detail/3208
- https://zhi.oscs1024.com/4505.html
- https://cloud.baidu.com/article/3257457
- https://zone.ci/aliyun/ali_highrisk/303488.html
- https://www.cnvd.org.cn/patchInfo/show/345106
- https://blog.csdn.net/afeng12345678/article/details/132028042
- https://cn-sec.com/archives/1835985.html
- https://github.com/PowerJob/PowerJob/issues/1167
- https://app.opencve.io/cve/?vendor=powerjob
- https://nvd.nist.gov/vuln/detail/CVE-2025-14518
- https://www.sentinelone.com/vulnerability-database/cve-2025-11581/
- https://www.sentinelone.com/vulnerability-database/cve-2026-5736/
