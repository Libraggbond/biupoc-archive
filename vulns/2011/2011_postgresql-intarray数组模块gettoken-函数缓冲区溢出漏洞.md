---
title: PostgreSQL intarray数组模块gettoken()函数缓冲区溢出漏洞
cve: ''
severity: 中危
type: 整数溢出
vendor: postgresql
product: PostgreSQL
published: '2011-02-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CVCbw_LKA1J4iojIbCxmwY9YD7yCP82O5NOk40DVTbCsC9N4280erkOeqeGWOrFro79H0VULtk8NEps5kIu8idIINCBC5x_kffVvutiHJ0mTipW4gLE9zXGHiLuV
references:
- https://stack.chaitin.com/vuldb/detail/b031724a-6b04-4493-9575-fe18c05abffc
---

# PostgreSQL intarray数组模块gettoken()函数缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CVCbw_LKA1J4iojIbCxmwY9YD7yCP82O5NOk40DVTbCsC9N4280erkOeqeGWOrFro79H0VULtk8NEps5kIu8idIINCBC5x_kffVvutiHJ0mTipW4gLE9zXGHiLuV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：整数溢出
- **影响产品**：PostgreSQL
- **收录日期**：2011-02-02
- **PoC 状态**：Not yet public

## 描述

PostgreSQL 是一款高级对象-关系型数据库管理系统，支持扩展的SQL标准子集。 PostgreSQL 9.0.3之前的9.0.x版本，8.4.7之前的8.4.x版本，8.3.14之前的8.3.x版本，以及8.2.20之前的8.2.x版本中的intarray数组模块中的contrib/intarray/_int_bool.c文件中的gettoken函数中存在缓冲区溢出漏洞。远程攻击者可以借助向未明函数传递的带有超大数字的整数，导致拒绝服务(崩溃)并可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b031724a-6b04-4493-9575-fe18c05abffc
