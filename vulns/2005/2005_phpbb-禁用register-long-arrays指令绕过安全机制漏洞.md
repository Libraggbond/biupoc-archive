---
title: phpBB 禁用register_long_arrays指令绕过安全机制漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: php
product: PHP
published: '2005-11-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8xbiTmbBvRidsYYS6JulpFoi1mWCYzXcEldrnciYhfFJRKb72nG575XzsD0VuQ5VrcevR68ssiGMS7waacOtU3-jiFp3jcIsdKAA1EhboqSb0s4CpQzv9Vo
references:
- https://stack.chaitin.com/vuldb/detail/0468f795-7242-4dbc-bb5d-7868527c55d0
---

# phpBB 禁用register_long_arrays指令绕过安全机制漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8xbiTmbBvRidsYYS6JulpFoi1mWCYzXcEldrnciYhfFJRKb72nG575XzsD0VuQ5VrcevR68ssiGMS7waacOtU3-jiFp3jcIsdKAA1EhboqSb0s4CpQzv9Vo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2005-11-02
- **PoC 状态**：Not yet public

## 描述

phpBB 2是一个论坛软件，使用PHP语言开发的并开放其原始码。 phpBB 2.0.17和更早版本中，如果禁用register_long_arrays指令，就能让远程攻击者修改全局变量并绕过安全机制，因为PHP并未定义关联的HTTP_*变量。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/0468f795-7242-4dbc-bb5d-7868527c55d0
