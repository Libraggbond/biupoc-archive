---
title: phpMyAdmin 安全漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: php
product: PHP
published: '2018-06-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EbZknfCZbPcb3n-WA8Sn9WVfKCI3uWu2qgjAuURFN2sUOBBn4t9_UXs5w9ALGzrJ
references:
- https://stack.chaitin.com/vuldb/detail/a5971fba-facc-43b9-9126-2a0941883220
---

# phpMyAdmin 安全漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EbZknfCZbPcb3n-WA8Sn9WVfKCI3uWu2qgjAuURFN2sUOBBn4t9_UXs5w9ALGzrJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2018-06-22
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin是phpMyAdmin团队开发的一套免费的、基于Web的MySQL数据库管理工具。该工具能够创建和删除数据库，创建、删除、修改数据库表，执行SQL脚本命令等。 phpMyAdmin 4.8.2之前的4.8.x版本中存在安全漏洞。攻击者可利用该漏洞包含（查看并可能执行）服务器上的文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a5971fba-facc-43b9-9126-2a0941883220
