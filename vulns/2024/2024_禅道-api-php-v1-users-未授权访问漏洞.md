---
title: 禅道 /api.php/v1/users 未授权访问漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: 禅道
product: 禅道
published: '2024-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bRp6zJmxSGkpLHliA6p6u4eTZZ-yM64u1TKsh5CcqHKOl5nktmZMD4k7dxz2ETqYmUV0CzyfxzIAL3v3mGpkcBEc-LgStz09LA
references:
- https://gobysec.net/updates#Zen
---

# 禅道 /api.php/v1/users 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bRp6zJmxSGkpLHliA6p6u4eTZZ-yM64u1TKsh5CcqHKOl5nktmZMD4k7dxz2ETqYmUV0CzyfxzIAL3v3mGpkcBEc-LgStz09LA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：禅道
- **收录日期**：2024-04-28
- **PoC 状态**：Not yet public

## 描述

禅道是一款开源的项目管理软件，旨在帮助团队高效地进行项目管理和协作。它提供了诸如需求管理、任务管理、缺陷跟踪、文档管理、团队协作等功能，使团队能够更好地组织项目、分配任务、追踪进度并与团队成员进行沟通。禅道/api.php/v1/users存在未授权访问漏洞，攻击者可以未授权在该接口下创建管理员账户并接管后台，进而可能利用其他后台漏洞实现远程代码执行，严重威胁系统安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Zen
