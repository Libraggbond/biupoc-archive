---
title: Cloudlog /delete_oqrs_line SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: magicbug
product: Cloudlog
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c_tuvuBSx0iltU-3P3tZDoGVd18uU4I0pTMT6m8ZV8QvF6cmTwCgxML-DQKUvFC1dhJpPAqMDa7CQ0CbFhYmwcTwu4g
references: []
---

# Cloudlog /delete_oqrs_line SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c_tuvuBSx0iltU-3P3tZDoGVd18uU4I0pTMT6m8ZV8QvF6cmTwCgxML-DQKUvFC1dhJpPAqMDa7CQ0CbFhYmwcTwu4g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Cloudlog
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

Cloudlog 是一个自托管的 PHP 应用程序，可让您在任何地方记录您的业余无线电联系人。使用PHP和MySQL构建的基于Web的业余无线电记录应用程序支持从HF到微波的一般站记录任务。Cloudlog delete_oqrs_line 接口存在未授权SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
