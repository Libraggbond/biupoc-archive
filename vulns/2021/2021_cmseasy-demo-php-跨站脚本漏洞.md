---
title: CmsEasy demo.php-跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: ''
product: CmsEasy
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/R3csgfFIYY4Hh2w02QcKLZ0cVVibIrmGKgqDVauneaUSOweq1mivqFnbufvxw-cEgwF7U3VsVKaDI2Xc8Os
references:
- https://www.ddpoc.com/DVB-2021-861.html
---

# CmsEasy demo.php-跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R3csgfFIYY4Hh2w02QcKLZ0cVVibIrmGKgqDVauneaUSOweq1mivqFnbufvxw-cEgwF7U3VsVKaDI2Xc8Os) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：CmsEasy
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】CmsEas 【漏洞描述】 该系统demo.php页面直接将$_GET到的变量输出在script标签内，造成了XSS。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-861.html
