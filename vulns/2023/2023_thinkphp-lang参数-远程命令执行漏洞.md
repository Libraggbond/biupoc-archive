---
title: ThinkPHP lang参数 远程命令执行漏洞
cve: ''
severity: 严重
type: 路径遍历
vendor: php
product: PHP
published: '2023-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8Hxc-K1TE08y762b___jy0Ew4AsIepr3Dgo5QCsKkW5KfctMnHdPLSpcYarG5YlUNeBz3Tl65A7d08QqGuQ3pDIZUIB2oUE
references:
- https://stack.chaitin.com/vuldb/detail/26e7e295-d534-41c7-b1e0-a546f79f5fcf
---

# ThinkPHP lang参数 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8Hxc-K1TE08y762b___jy0Ew4AsIepr3Dgo5QCsKkW5KfctMnHdPLSpcYarG5YlUNeBz3Tl65A7d08QqGuQ3pDIZUIB2oUE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：路径遍历
- **影响产品**：PHP
- **收录日期**：2023-07-11
- **PoC 状态**：Not yet public

## 描述

顶想信息科技 ThinkPHP是中国顶想信息科技公司的一套基于PHP的、开源的、轻量级Web应用程序开发框架。 ThinkPHP Framework 6.0.14 之前版本存在安全漏洞，该漏洞源于允许在启用语言包功能（lang_switch_on=true）时通过 lang 参数包含本地文件，攻击者利用该漏洞可以执行任意操作系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/26e7e295-d534-41c7-b1e0-a546f79f5fcf
