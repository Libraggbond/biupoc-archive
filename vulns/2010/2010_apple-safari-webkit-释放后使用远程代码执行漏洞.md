---
title: Apple Safari WebKit 释放后使用远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: apple
product: Apple Safari WebKit
published: '2010-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V62DEM16m11c8OeipWGvbX_h6opmS89fkv6uBIpWJH6rvr9N7wqyi7ZHKgFYnA4IPCjMLDzpekG_SIXAX2sCeI3tLFXmJ1PjKTyFRU_jH8-FVq6Mj_o
references:
- https://avd.aliyun.com/detail?id=AVD-2025-43529
- https://support.apple.com/zh-cn/102735
- https://www.secrss.com/articles/54825
- https://qkl.seebug.org/vuldb/ssvid-61195
- https://support.apple.com/en-us/125892
- https://zeropath.com/blog/webkit-cve-2023-43000-summary
- https://socprime.com/blog/cve-2025-14174-vulnerability/
- https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2025-117/
- https://blog.exodusintel.com/2025/08/04/oops-safari-i-think-you-spilled-something/
- https://support.apple.com/zh-cn/103061
---

# Apple Safari WebKit 释放后使用远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V62DEM16m11c8OeipWGvbX_h6opmS89fkv6uBIpWJH6rvr9N7wqyi7ZHKgFYnA4IPCjMLDzpekG_SIXAX2sCeI3tLFXmJ1PjKTyFRU_jH8-FVq6Mj_o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Apple Safari WebKit
- **收录日期**：2010-06-12
- **PoC 状态**：Not yet public

## 描述

Apple Apple Safari是美国苹果（Apple）公司开发的一款Web浏览器，是Mac OS X和iOS操作系统附带的默认浏览器。 Windows和Mac OS X上运行的Apple Safari的WebKit存在释放后使用漏洞，用户辅助的远程攻击者可利用与拖放过程中出现的关闭窗口操作相关的向量执行任意代码或引发拒绝服务(应用程序崩溃)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-43529
- https://support.apple.com/zh-cn/102735
- https://www.secrss.com/articles/54825
- https://qkl.seebug.org/vuldb/ssvid-61195
- https://support.apple.com/en-us/125892
- https://zeropath.com/blog/webkit-cve-2023-43000-summary
- https://socprime.com/blog/cve-2025-14174-vulnerability/
- https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2025-117/
- https://blog.exodusintel.com/2025/08/04/oops-safari-i-think-you-spilled-something/
- https://support.apple.com/zh-cn/103061
