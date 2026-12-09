---
title: 用友BIP数据应用服务存在SQL注入漏洞的安全补丁
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友BIP数据应用服务
published: '2025-03-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/x4U4EZ-I7ZFTPYbQBwnjp6YpUe9imgDD0sUOH-eYUqHsXkXSpXgVThHehhMPX2Fcas-TBEB9NNqPmncmU02rDPaNWNS0G_BsxMI1ssWUx0geIwg0a0V7Nw_d
references:
- https://www.cnvd.org.cn/patchInfo/show/805901
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-06274
- https://security.yonyou.com/#/noticeInfo?id=677
- https://avd.aliyun.com/detail?id=AVD-2025-1794821
---

# 用友BIP数据应用服务存在SQL注入漏洞的安全补丁

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x4U4EZ-I7ZFTPYbQBwnjp6YpUe9imgDD0sUOH-eYUqHsXkXSpXgVThHehhMPX2Fcas-TBEB9NNqPmncmU02rDPaNWNS0G_BsxMI1ssWUx0geIwg0a0V7Nw_d) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友BIP数据应用服务
- **收录日期**：2025-03-12
- **PoC 状态**：Not yet public

## 描述

攻击者可利用此漏洞执行SQL命令,通过任意文件读取漏洞获取到用户敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/patchInfo/show/805901
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-06274
- https://security.yonyou.com/#/noticeInfo?id=677
- https://avd.aliyun.com/detail?id=AVD-2025-1794821
