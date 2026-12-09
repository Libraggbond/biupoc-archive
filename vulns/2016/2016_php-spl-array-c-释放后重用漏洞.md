---
title: PHP‘spl_array.c’释放后重用漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: php
product: PHP
published: '2016-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wjseIRnTRQVuwWdV8ATYH7hFoTsbBCzW4E6XqAk97ROI4SZQa36O8KUR1fcyLFlNsD36k5FyK0AUUTiwn7QJVyGqYic
references:
- https://stack.chaitin.com/vuldb/detail/00acac4e-1fb2-4727-8158-a7922f2d754e
---

# PHP‘spl_array.c’释放后重用漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wjseIRnTRQVuwWdV8ATYH7hFoTsbBCzW4E6XqAk97ROI4SZQa36O8KUR1fcyLFlNsD36k5FyK0AUUTiwn7QJVyGqYic) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2016-01-19
- **PoC 状态**：Not yet public

## 描述

PHP（PHP：Hypertext Preprocessor，PHP：超文本预处理器）是PHP Group和开放源代码社区共同维护的一种开源的通用计算机脚本语言。该语言主要用于Web开发，支持多种数据库及操作系统。 PHP的ext/spl/spl_array.c文件中的SPL反序列化实现中存在释放后重用漏洞。远程攻击者可借助特制的序列化数据（可触发数组字段不正确使用）利用该漏洞执行任意代码。以下版本受到影响：PHP 5.4.44之前版本，5.5.28之前5.5.x版本，5.6.12之前5.6.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/00acac4e-1fb2-4727-8158-a7922f2d754e
