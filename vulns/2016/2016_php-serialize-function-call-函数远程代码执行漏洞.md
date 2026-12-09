---
title: PHP‘serialize_function_call()’函数远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: php
product: PHP
published: '2016-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8VrHtl6FM92x5jomspvAjNwafY0ttgnncmMsqYdAXgsW2zSSFPQWRFzb7w2iW-s7V1y0hE_IICKTT2Blz_kH0-nX0l9e_IM3ndBOuO7RNvkPPO_laj3M4lmeXw
references:
- https://bugs.php.net/70388
- https://www.tenablecloud.cn/plugins/nessus/85885
- https://www.tenablecloud.cn/plugins/was/98805
---

# PHP‘serialize_function_call()’函数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8VrHtl6FM92x5jomspvAjNwafY0ttgnncmMsqYdAXgsW2zSSFPQWRFzb7w2iW-s7V1y0hE_IICKTT2Blz_kH0-nX0l9e_IM3ndBOuO7RNvkPPO_laj3M4lmeXw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2016-01-19
- **PoC 状态**：Not yet public

## 描述

PHP（PHP：Hypertext Preprocessor，PHP：超文本预处理器）是PHP Group和开放源代码社区共同维护的一种开源的通用计算机脚本语言。该语言主要用于Web开发，支持多种数据库及操作系统。 PHP的ext/soap/soap.c文件中的‘SoapClient __call’方法中存在安全漏洞，该漏洞源于程序没有正确验证头部字段。远程攻击者可借助特制的序列化数据（触发‘serialize_function_call’函数中的类型混淆），利用该漏洞执行任意代码。以下版本受到影响：PHP 5.4.45之前版本，5.5.29之前5.5.x版本，5.6.13之前5.6.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bugs.php.net/70388
- https://www.tenablecloud.cn/plugins/nessus/85885
- https://www.tenablecloud.cn/plugins/was/98805
