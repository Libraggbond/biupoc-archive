---
title: PHP CGI Windows平台远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: php
product: PHP
published: '2024-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GzexG1zZ1sjalnJ4h-MH_6c54QjVmCOcZBJ_6PQ9C8vEkXD6wfIY1QVEDhknzZusRacEGHX5dh83qfA0zW5vu45zQgINXg0j
references: []
---

# PHP CGI Windows平台远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GzexG1zZ1sjalnJ4h-MH_6c54QjVmCOcZBJ_6PQ9C8vEkXD6wfIY1QVEDhknzZusRacEGHX5dh83qfA0zW5vu45zQgINXg0j) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2024-06-07
- **PoC 状态**：Not yet public

## 描述

PHP 在设计时忽略了 Windows 中的 Best-Fit 字符转换特性。当 PHP-CGI 在 Windows 平台上运行并使用特定语系（如简体中文936、繁体中文950、日文932等）时，攻击者可以构造特殊查询字符串。URL 解码后，这些字符串可能包含特定非ASCII字符，这些字符在 Windows 系统上会被映射为连字符，从而绕过 CVE-2012-1823 及 CVE-2012-2311 补丁，构造 cgi 模式的命令行参数，执行任意 PHP 代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
