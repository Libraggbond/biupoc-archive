---
title: 金和OA EpassInitTakenSnInva接口存在SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 金和
product: ''
published: '2026-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ps7DHZq-9yfgsWsN2rMjrTaX9KMAZVsJYmuopzzRa3bvkY1hnV1Sdq6zCh1zxYRo2j70cSOF6WrKraqli-PvkNB3H46eS_EhBcHU4HSm2y1SEeE
references:
- https://www.ddpoc.com/DVB-2026-11559.html
---

# 金和OA EpassInitTakenSnInva接口存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ps7DHZq-9yfgsWsN2rMjrTaX9KMAZVsJYmuopzzRa3bvkY1hnV1Sdq6zCh1zxYRo2j70cSOF6WrKraqli-PvkNB3H46eS_EhBcHU4HSm2y1SEeE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **收录日期**：2026-08-05
- **PoC 状态**：Not yet public

## 描述

金和OAEpassInitTakenSnInva接口存在SQL注入漏洞，攻击者除了可以利用SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11559.html
