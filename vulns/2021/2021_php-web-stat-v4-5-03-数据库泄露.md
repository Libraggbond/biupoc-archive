---
title: php web stat v4.5.03-数据库泄露
cve: ''
severity: 高危
type: SQL注入
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a3z9oZ20VjNrdW-8410pRliRDDS8TI22Anzsd2aCI_zCB_B8XrmAHs8QgJ0YOMg1O4fNn5a8OvQRkQjURg
references:
- https://www.ddpoc.com/DVB-2021-1326.html
---

# php web stat v4.5.03-数据库泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a3z9oZ20VjNrdW-8410pRliRDDS8TI22Anzsd2aCI_zCB_B8XrmAHs8QgJ0YOMg1O4fNn5a8OvQRkQjURg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】PHPWEB 【漏洞描述】 直接访问攻击者想要的敏感数据 ，包括配置文件、日志、源代码等，配合其它漏洞的综合利用，攻击者可以轻易的获取更高的权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1326.html
