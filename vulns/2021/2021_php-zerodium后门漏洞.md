---
title: PHP zerodium后门漏洞
cve: ''
severity: 严重
type: 后门
vendor: php
product: PHP
published: '2021-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/abaq3CrwWVj5O7wmZNox-Mihb64si5UhyTML-AxjbpZNWJaRwok45jw1ehYqK2WXxg
references:
- https://www.ddpoc.com/DVB-2021-2431.html
---

# PHP zerodium后门漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/abaq3CrwWVj5O7wmZNox-Mihb64si5UhyTML-AxjbpZNWJaRwok45jw1ehYqK2WXxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：后门
- **影响产品**：PHP
- **收录日期**：2021-04-28
- **PoC 状态**：Not yet public

## 描述

PHP开发工程师JakeBirchall在对其中一个恶意COMMIT的分析过程中发现，在代码中注入的后门是来自一个PHP代码被劫持的网站上，并且采用了远程代码执行的操作，并且攻击者盗用了PHP开发人员的名义来提交此COMMIT。PHP存在zerodium后门漏洞，攻击者可利用漏洞获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2431.html
