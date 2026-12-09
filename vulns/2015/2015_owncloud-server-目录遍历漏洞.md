---
title: OwnCloud Server 目录遍历漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: ownCloud Server
published: '2015-10-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XFbHmRtTt69zJ6aLw9bB3Rrod8yUr0cvSmsutBWzZsZpP0bYcORMDINH7YDyGBMvdStkeeK2czkHFas
references: []
---

# OwnCloud Server 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XFbHmRtTt69zJ6aLw9bB3Rrod8yUr0cvSmsutBWzZsZpP0bYcORMDINH7YDyGBMvdStkeeK2czkHFas) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：ownCloud Server
- **收录日期**：2015-10-26
- **PoC 状态**：Not yet public

## 描述

ownCloud是德国ownCloud公司的一套免费且开源的个人云存储解决方案，它提供文件管理、音乐存储、日历等功能。ownCloud server是一个服务器版。 OwnCloud Server 8.0.6之前版本和8.1.1之前8.1.x版本中存在目录遍历漏洞，该漏洞源于index.php/apps/files/ajax/scan.php脚本没有充分过滤‘dir’参数。远程攻击者可借助目录遍历字符‘..’利用该漏洞列出目录内容，并造成拒绝服务（CPU资源消耗）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
