---
title: OwnCloud Server 资源管理错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: ownCloud Server
published: '2016-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QNOVGRzYR2_wFgA07w8G65WdYkzUhy6DBuyS1SY4WjEtc-Ls5sd13twI6G2J8ZE9DHti0Ey51OQ317XVgOfjH23pcg
references: []
---

# OwnCloud Server 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QNOVGRzYR2_wFgA07w8G65WdYkzUhy6DBuyS1SY4WjEtc-Ls5sd13twI6G2J8ZE9DHti0Ey51OQ317XVgOfjH23pcg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：ownCloud Server
- **收录日期**：2016-01-09
- **PoC 状态**：Not yet public

## 描述

ownCloud是德国ownCloud公司的一套免费且开源的个人云存储解决方案，它提供文件管理、音乐存储、日历等功能。ownCloud server是一个服务器版。 OwnCloud Server中存在安全漏洞，该漏洞源于index.php/apps/files/ajax/scan.php脚本没有充分过滤‘force’参数。远程攻击者可利用该漏洞获取目录列表中的敏感信息，造成拒绝服务（CPU资源消耗）。以下版本受到影响：OwnCloud Server 8.0.10之前版本，8.1.5之前8.1.x版本，8.2.2之前8.2.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
