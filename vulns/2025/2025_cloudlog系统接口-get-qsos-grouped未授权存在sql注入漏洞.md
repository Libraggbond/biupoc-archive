---
title: Cloudlog系统接口 get_qsos_grouped未授权存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: magicbug
product: Cloudlog
published: '2025-03-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aD8dF8gJJ95b3rxDuUPZKmFVF_JpCrvWpbw5xFx53AfTnZwnP-ljWX74EoDMnjUYws8JCAPAT10enxyxWTfOhEFYgiAqZhpxOzsQ0OPeOTfKb69Sl-jdYWs0_53T6w
references:
- https://www.ddpoc.com/DVB-2025-8983.html
- https://ddpoc.com/DVB-2024-8320.html
- https://www.ddpoc.com/DVB-2024-8602.html
---

# Cloudlog系统接口 get_qsos_grouped未授权存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aD8dF8gJJ95b3rxDuUPZKmFVF_JpCrvWpbw5xFx53AfTnZwnP-ljWX74EoDMnjUYws8JCAPAT10enxyxWTfOhEFYgiAqZhpxOzsQ0OPeOTfKb69Sl-jdYWs0_53T6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Cloudlog
- **收录日期**：2025-03-19
- **PoC 状态**：Not yet public

## 描述

Cloudlog 是一个自托管的 PHP 应用程序，可让您在任何地方记录您的业余无线电联系人。Cloudlog get_qsos_grouped接口存在未授权SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8983.html
- https://ddpoc.com/DVB-2024-8320.html
- https://www.ddpoc.com/DVB-2024-8602.html
