---
title: phpMyAdmin /scripts/setup.php 存在反序列化
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: php
product: PHP
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/h3EvZ0i5ZizW65qwtLqUL7YI4rEJT7-b6INleoC08JnwLoU3o_MLZKT4Q4BsVO1cytf2pl8J0izPxhpLBxXaNAH39VdUAuFTIQ
references:
- https://stack.chaitin.com/vuldb/detail/c85497ba-fdc0-452a-8f5d-6ddb90bf268e
---

# phpMyAdmin /scripts/setup.php 存在反序列化

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h3EvZ0i5ZizW65qwtLqUL7YI4rEJT7-b6INleoC08JnwLoU3o_MLZKT4Q4BsVO1cytf2pl8J0izPxhpLBxXaNAH39VdUAuFTIQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：PHP
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin 是一个以PHP为基础，以Web-Base方式架构在网站主机上的MySQL的数据库管理工具，让管理者可用Web接口管理MySQL数据库。 phpmyadmin 2.x版本中存在一处反序列化漏洞，通过该漏洞，攻击者可以读取任意文件或执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/c85497ba-fdc0-452a-8f5d-6ddb90bf268e
