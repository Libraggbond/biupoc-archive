---
title: phpMyAdmin 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: php
product: PHP
published: '2023-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M9RP2monrOgacXNQplVXGCjA6Oo-wqMqZ9P6kYWUxw9psOY32jKUu1yoYaGvkFtwTaiocUGFzw0mIWCQ5Jw
references:
- https://stack.chaitin.com/vuldb/detail/c9e211b9-0812-4f7d-9362-6ba18b7d3d58
---

# phpMyAdmin 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M9RP2monrOgacXNQplVXGCjA6Oo-wqMqZ9P6kYWUxw9psOY32jKUu1yoYaGvkFtwTaiocUGFzw0mIWCQ5Jw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：PHP
- **收录日期**：2023-07-11
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin是phpMyAdmin团队的一套免费的、基于Web的MySQL数据库管理工具。该工具能够创建和删除数据库，创建、删除、修改数据库表，执行SQL脚本命令等。 phpMyAdmin 4.9.0之前版本中存在跨站请求伪造漏洞。该漏洞源于WEB应用未充分验证请求是否来自可信用户。攻击者可利用该漏洞通过受影响客户端向服务器发送非预期的请求。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/c9e211b9-0812-4f7d-9362-6ba18b7d3d58
