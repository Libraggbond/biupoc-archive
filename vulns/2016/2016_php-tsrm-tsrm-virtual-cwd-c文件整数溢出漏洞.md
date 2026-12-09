---
title: PHP TSRM/tsrm_virtual_cwd.c文件整数溢出漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: php
product: PHP
published: '2016-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XFqTkzqCPId6OM_uwWengIM6JHpQW_otMPhCWd1PjpMvichvuRBnl1iiXmdSP52mSe3Cxol_oTFuuT758-CHdO1C1KPHPzIkk9oK54cX
references: []
---

# PHP TSRM/tsrm_virtual_cwd.c文件整数溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XFqTkzqCPId6OM_uwWengIM6JHpQW_otMPhCWd1PjpMvichvuRBnl1iiXmdSP52mSe3Cxol_oTFuuT758-CHdO1C1KPHPzIkk9oK54cX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2016-07-25
- **PoC 状态**：Not yet public

## 描述

PHP（PHP：Hypertext Preprocessor，PHP：超文本预处理器）是PHP Group和开放源代码社区共同维护的一种开源的通用计算机脚本语言。该语言主要用于Web开发，支持多种数据库及操作系统。 PHP中的TSRM/tsrm_virtual_cwd.c文件中的‘virtual_file_ex’函数存在整数溢出漏洞。远程攻击者可通过提取ZIP压缩文件利用该漏洞造成拒绝服务（基于栈的缓冲区溢出）。以下版本受到影响：PHP 5.5.38之前的版本，5.6.24之前的5.6.x版本，7.0.9之前的7.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
