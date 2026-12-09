---
title: phpcms2008 任意PHP-代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4YJjrW6tdPEheGQfxKwHmViYnNPuVFzXbkEuB3rBFUT_YPaYo6xqdB-tn8FBGb9_Bcl0IRpv9TMxhY1qxTMzQ7Rc
references:
- https://www.ddpoc.com/DVB-2021-1329.html
---

# phpcms2008 任意PHP-代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4YJjrW6tdPEheGQfxKwHmViYnNPuVFzXbkEuB3rBFUT_YPaYo6xqdB-tn8FBGb9_Bcl0IRpv9TMxhY1qxTMzQ7Rc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】phpcms2008 【涉及版本】phpcms2008 【漏洞描述】由于开发人员编写源码，没有针对代码中可执行的特殊函数入口做过滤，导致客户端可以提交恶意构造语句提交，并交由服务器端执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1329.html
