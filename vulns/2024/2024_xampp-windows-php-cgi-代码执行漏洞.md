---
title: XAMPP Windows PHP-CGI 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: microsoft
product: XAMPP Windows PHP-CGI
published: '2024-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zIMv1hkV06HrXhlO6AETDciSBjIi_x5zMZPICnAOyl8w01s-2v2hYoKv1EZ9181tQHahPZn0Zafy7sE_rj_A2Yk
references:
- https://gobysec.net/updates#XAMPP
---

# XAMPP Windows PHP-CGI 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zIMv1hkV06HrXhlO6AETDciSBjIi_x5zMZPICnAOyl8w01s-2v2hYoKv1EZ9181tQHahPZn0Zafy7sE_rj_A2Yk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：XAMPP Windows PHP-CGI
- **收录日期**：2024-06-12
- **PoC 状态**：Not yet public

## 描述

PHP是一种在服务器端执行的脚本语言,在 PHP 的 8.3.8 版本之前存在命令执行漏洞,由于 Windows 的 "Best-Fit Mapping" 特性,在处理查询字符串时,非ASCII字符可能被错误地映射为破折号（-）,导致命令行参数解析错误,当 php_cgi 运行在Windows平台上，且代码页为繁体中文、简体中文或日文时，攻击者可以通过特定的查询字符串注入恶意参数，从而执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#XAMPP
