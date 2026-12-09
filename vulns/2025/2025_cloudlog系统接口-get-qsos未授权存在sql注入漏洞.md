---
title: Cloudlog系统接口 get_qsos未授权存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: magicbug
product: Cloudlog
published: '2025-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rKLQdV7hZ8Xz-4bgnIQQgD8fJl4nsanBsQiK7jtiVFy2VhkbHut36L7XS7nJaIp1CkqVX_yY-rYkXsvS0B2Be33th5fru6sCOFxm9v0OJTxbvWN11DE
references:
- https://www.ddpoc.com/DVB-2025-8963.html
---

# Cloudlog系统接口 get_qsos未授权存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rKLQdV7hZ8Xz-4bgnIQQgD8fJl4nsanBsQiK7jtiVFy2VhkbHut36L7XS7nJaIp1CkqVX_yY-rYkXsvS0B2Be33th5fru6sCOFxm9v0OJTxbvWN11DE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Cloudlog
- **收录日期**：2025-03-14
- **PoC 状态**：Not yet public

## 描述

Cloudlog get_qsos 接口存在未授权SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8963.html
