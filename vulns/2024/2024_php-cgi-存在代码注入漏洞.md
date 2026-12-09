---
title: PHP CGI 存在代码注入漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: php
product: PHP
published: '2024-06-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IqFlQ_0JeZ_ens7q5w4XrsXNFHbhoqGQQXum4UcMlEJY_Zz2ijbk8ZiAF3cmfiBn7vnhXKiFLjzSvO8
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11424
---

# PHP CGI 存在代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IqFlQ_0JeZ_ens7q5w4XrsXNFHbhoqGQQXum4UcMlEJY_Zz2ijbk8ZiAF3cmfiBn7vnhXKiFLjzSvO8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：PHP
- **收录日期**：2024-06-08
- **PoC 状态**：Not yet public

## 描述

PHP是一种在服务器端执行的脚本语言。PHP存在操作系统命令注入漏洞，该漏洞源于在特定条件下，Windows系统使用“Best-Fit”行为替换命令行中的字符，这可能导致PHP CGI模块错误地将这些字符解释为PHP选项，从而泄露脚本的源代码，在服务器上运行任意PHP代码等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11424
