---
title: 全新UI自助打印小程序系统 /api/controller/Shop.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 全新UI自助打印小程序系统
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/czSj7_VbVUrW8NdWaE97XSoUlNgLe6TK5cjwhrofoY7l1NaLtep6mcrIxQeMZETNPUWE6FuODvpNlLMEFJlY8XaLnMqOQglQIdNHGAXgkjWOqZGhGlYFiBNmYS4a_5NdLEq5W9Kkklw
references:
- https://ddpoc.com/DVB-2024-8469.html
- https://www.tutusec.com/1486.html
- https://www.gm7.org/archives/32778
- https://www.tutusec.com/page/15?orderby=views
- https://www.ymscai.com/source/show/1383.html
---

# 全新UI自助打印小程序系统 /api/controller/Shop.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/czSj7_VbVUrW8NdWaE97XSoUlNgLe6TK5cjwhrofoY7l1NaLtep6mcrIxQeMZETNPUWE6FuODvpNlLMEFJlY8XaLnMqOQglQIdNHGAXgkjWOqZGhGlYFiBNmYS4a_5NdLEq5W9Kkklw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：全新UI自助打印小程序系统
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

全新UI自助打印小程序系统在/api/controller/Shop.php接口存在SQL注入漏洞。未经身份验证的远程攻击者可以利用该漏洞从数据库中获取信息（如管理员后台密码、网站用户个人信息），在高权限情况下，可能会向服务器写入木马以进一步访问服务器系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-8469.html
- https://www.tutusec.com/1486.html
- https://www.gm7.org/archives/32778
- https://www.tutusec.com/page/15?orderby=views
- https://www.ymscai.com/source/show/1383.html
