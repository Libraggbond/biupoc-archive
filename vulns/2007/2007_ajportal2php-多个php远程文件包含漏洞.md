---
title: AJPortal2PHP 多个PHP远程文件包含漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: php
product: PHP
published: '2007-04-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3a4g8HAGKArus4Lofu8iQ4Es7siFNhUnVfx1I_nwyU_QDIHGoDKRUfEFLJpQDFljqaE5BRVpphr9WYItt8hKCSERMGwMjGxFaw
references: []
---

# AJPortal2PHP 多个PHP远程文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3a4g8HAGKArus4Lofu8iQ4Es7siFNhUnVfx1I_nwyU_QDIHGoDKRUfEFLJpQDFljqaE5BRVpphr9WYItt8hKCSERMGwMjGxFaw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2007-04-19
- **PoC 状态**：Not yet public

## 描述

AjPortal2Php中存在多个PHP远程文件包含漏洞。远程攻击者可以借助提交到includes/中的(1)begin.inc.php,(2)connection.inc.php,(3)events.inc.php,(4)footer.inc.php,(5)header.inc.php,(6)menuleft.inc.php或(7)pages.inc.php文件的PagePrefix参数中的一个URL，执行任意的PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
