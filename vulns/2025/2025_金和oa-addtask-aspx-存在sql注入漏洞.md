---
title: 金和OA AddTask.aspx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA
published: '2025-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YuRpKG9dclwI4QUrwOwYZ4RTsey_EaWsZUXj1PKobjhxuh0Kjv_WbO_jISbtlo0Ii7v2afa7oI_5ulN4dGGxfKWimhAHuw
references:
- https://mrxn.net/jswz/jhsoft-AddTask-sqli-xxe.html
- https://www.gm7.org/archives/96707
- https://www.ddpoc.com/DVB-2025-9596.html
- https://hardware.clicksun.cn/mis/bbs/showapp.asp?id=33001
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5/page/10
---

# 金和OA AddTask.aspx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YuRpKG9dclwI4QUrwOwYZ4RTsey_EaWsZUXj1PKobjhxuh0Kjv_WbO_jISbtlo0Ii7v2afa7oI_5ulN4dGGxfKWimhAHuw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA
- **收录日期**：2025-07-10
- **PoC 状态**：Not yet public

## 描述

金和OA C6 AddTask.aspx 接口处存在SQL注入漏洞，攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/jhsoft-AddTask-sqli-xxe.html
- https://www.gm7.org/archives/96707
- https://www.ddpoc.com/DVB-2025-9596.html
- https://hardware.clicksun.cn/mis/bbs/showapp.asp?id=33001
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5/page/10
