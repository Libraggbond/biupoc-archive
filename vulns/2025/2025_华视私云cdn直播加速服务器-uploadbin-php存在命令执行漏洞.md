---
title: 华视私云CDN直播加速服务器 uploadBin.php存在命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: CDN
published: '2025-01-13 11:47:05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cnc_Z1f7rBXppfDOVBcI7ZUfsNeoN4sHKbWJmO3r6iUob_Tuwa93-dR6r4OD5R1xwJp0VmXXeKyaAndr-YZ_hai2UAnhf7yrwkWM4KpRdb4ULbole3gsNU7cwMeN_Tv-Edx5Ge0
references:
- https://avd.aliyun.com/detail?id=AVD-2024-5241
- https://www.secevery.com/toBugInfo?id=1876537980158263298
---

# 华视私云CDN直播加速服务器 uploadBin.php存在命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cnc_Z1f7rBXppfDOVBcI7ZUfsNeoN4sHKbWJmO3r6iUob_Tuwa93-dR6r4OD5R1xwJp0VmXXeKyaAndr-YZ_hai2UAnhf7yrwkWM4KpRdb4ULbole3gsNU7cwMeN_Tv-Edx5Ge0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：CDN
- **收录日期**：2025-01-13 11:47:05
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-5241
- https://www.secevery.com/toBugInfo?id=1876537980158263298
