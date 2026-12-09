---
title: Joomla com_payplans 组件存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: joomla
product: Joomla
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WQenbB_JAXjxASro7el2ekUd1PSEQK7cpTqP-jSu3e0vBMJlVxbfFP3utZelVBZ0ITN7do1Fx1Fm8IkckFJ0cmWcZaIp1ABKVog
references:
- https://www.exploit-db.com/exploits/39936
- https://qkl.seebug.org/vuldb/ssvid-91843
- https://qkl.seebug.org/vuldb/ssvid-91858
- https://readybytes.in/blog/payplans-sql-injection-blog
- https://neosense.com/exploits/show/39936
- https://ganmax.com/webapps-joomla-payplans-com_payplans-extension-3-3-6-sql-injection/
---

# Joomla com_payplans 组件存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WQenbB_JAXjxASro7el2ekUd1PSEQK7cpTqP-jSu3e0vBMJlVxbfFP3utZelVBZ0ITN7do1Fx1Fm8IkckFJ0cmWcZaIp1ABKVog) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Joomla
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

Joomla系统com_payplans组件group_id参数存在SQL注入漏洞，可能造成数据泄漏，甚至服务器被入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/39936
- https://qkl.seebug.org/vuldb/ssvid-91843
- https://qkl.seebug.org/vuldb/ssvid-91858
- https://readybytes.in/blog/payplans-sql-injection-blog
- https://neosense.com/exploits/show/39936
- https://ganmax.com/webapps-joomla-payplans-com_payplans-extension-3-3-6-sql-injection/
