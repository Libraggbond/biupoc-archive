---
title: phpcms2008 urlencode导致-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NFWAzGyOX6bNe9tA3kq23qwOejDe7nFJ2jvM9VVFYmgIrRIg3vTaSARNMtxLez30gCOmZwxCVpTWhwNkBA
references:
- https://www.ddpoc.com/DVB-2021-1334.html
---

# phpcms2008 urlencode导致-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NFWAzGyOX6bNe9tA3kq23qwOejDe7nFJ2jvM9VVFYmgIrRIg3vTaSARNMtxLez30gCOmZwxCVpTWhwNkBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】phpcms 【漏洞描述】 该应用对用户输入的数据进行了很好的处理，但是由于url解码不当，导致恶意数据可以绕过安全机制的保护。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1334.html
