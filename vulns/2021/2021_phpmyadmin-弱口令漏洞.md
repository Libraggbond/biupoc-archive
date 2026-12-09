---
title: phpMyAdmin 弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: php
product: PHP
published: '2021-08-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2DN6lRXu0Or6KhT_WXpXuyAzegLxynItLYuLimxdQmEXU06dWA_-zGtAaGPNpm2IZZ8m
references:
- https://stack.chaitin.com/vuldb/detail/00000000-5a8a-7f5f-e098-8e7b4b857019
---

# phpMyAdmin 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2DN6lRXu0Or6KhT_WXpXuyAzegLxynItLYuLimxdQmEXU06dWA_-zGtAaGPNpm2IZZ8m) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：PHP
- **收录日期**：2021-08-03
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin 是一个用 PHP 编写的、基于 Web 的 MySQL 数据库管理工具软件。 通过该管理工具可以对 MySQL 进行各种操作，如何创建数据库，数据表和生成 MySQL 数据库脚本文件等该工具可以通过 Web 方式控制和操作 MySQL 数据库，可以完全对数据库进行操作，例如建立、复制、删除数据、执行 SQL 脚本命令等。通过该工具使得 MySQL 数据库的管理变得相当简单。弱口令（Weak password）没有严格和准确的定义，通常认为容易被别人猜测到或被破解工具破解的口令均为弱口令。弱口令指的是仅包含简单数字和字母的口令，例如 “123456”、“123abc” 等。因为这样的口令很容易被别人破解，从而使对应的账户面临风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/00000000-5a8a-7f5f-e098-8e7b4b857019
