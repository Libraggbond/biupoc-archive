---
title: Bugzilla群组创建带有提高特权漏洞
cve: ''
severity: 高危
type: 其他
vendor: mozilla
product: Bugzilla
published: '2002-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2cmpjgOBXgRMn9NX3X-h5de78sNdrLGr53iUgOMsq9ILTkMIHoHL05U8SrjtiwI7MYl9FXLPeku4Yx9szSh7GVHTbghysM8
references:
- https://stack.chaitin.com/vuldb/detail/dafdb037-3b0f-4e68-8eae-0ccbee80e187
---

# Bugzilla群组创建带有提高特权漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2cmpjgOBXgRMn9NX3X-h5de78sNdrLGr53iUgOMsq9ILTkMIHoHL05U8SrjtiwI7MYl9FXLPeku4Yx9szSh7GVHTbghysM8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Bugzilla
- **收录日期**：2002-10-28
- **PoC 状态**：Not yet public

## 描述

Bugzilla 2.14.x 2.14.4之前版本和2.16.x 2.16.1之前版本在"usebuggroups"功能可用并且超过47个群组被指定时，不能正确地计算多位数的比特值，该漏洞借助设置了多个比特的Perl数学函数的已知功能来授予用户额外许可。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/dafdb037-3b0f-4e68-8eae-0ccbee80e187
