---
title: PHP User-Agentt 远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,文件上传
vendor: php
product: PHP
published: '2023-09-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zDEJMn_QtxL2C6GVVzl4imyw4yChy0kZZt19OxyONmEHAomv_8bg_CGjiKVGDOPJ9AeeVZJ_mIqOvz05yc2XTAzdAA
references:
- https://gobysec.net/updates#PHP
---

# PHP User-Agentt 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zDEJMn_QtxL2C6GVVzl4imyw4yChy0kZZt19OxyONmEHAomv_8bg_CGjiKVGDOPJ9AeeVZJ_mIqOvz05yc2XTAzdAA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,文件上传
- **影响产品**：PHP
- **收录日期**：2023-09-22
- **PoC 状态**：Not yet public

## 描述

PHP 是一种流行的服务器端脚本语言，主要用于开发动态网站和 Web 应用程序。PHP 在 8.1.0-dev 版本中存在后门漏洞，攻击者可以通过发送 User-Agentt 头来执行任意代码，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#PHP
