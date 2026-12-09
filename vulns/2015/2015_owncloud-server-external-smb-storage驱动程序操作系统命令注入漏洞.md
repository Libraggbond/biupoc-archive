---
title: OwnCloud Server external SMB storage驱动程序操作系统命令注入漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: ownCloud Server
published: '2015-10-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tE7k6m11M7inX2-arS8806V3nFrBBDM5jL9YwlzawopVsF4x8mUxvQjEhAUYZ8_zviiTksYoEiPtCannEcCUQb-b2ey0_CblTF5QVdJQmuK9o8kvxoE7J7U99WwvPTqlUO3XN415UhGi
references: []
---

# OwnCloud Server external SMB storage驱动程序操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tE7k6m11M7inX2-arS8806V3nFrBBDM5jL9YwlzawopVsF4x8mUxvQjEhAUYZ8_zviiTksYoEiPtCannEcCUQb-b2ey0_CblTF5QVdJQmuK9o8kvxoE7J7U99WwvPTqlUO3XN415UhGi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：ownCloud Server
- **收录日期**：2015-10-22
- **PoC 状态**：Not yet public

## 描述

OwnCloud是德国OwnCloud公司的一套免费且开源的个人云存储解决方案；OwnCloud Server是一个服务器版。external SMB storage是其中的一个用于连接SMB来进行OwnCloud共享的驱动组件。 OwnCloud Server的external SMB storage驱动程序中存在安全漏洞。远程攻击者可借助文件中的‘; ’字符利用该漏洞执行任意SMB命令。以下版本受到影响：OwnCloud Server 6.0.8之前版本，7.0.6之前7.0.x版本，8.0.4之前8.0.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
