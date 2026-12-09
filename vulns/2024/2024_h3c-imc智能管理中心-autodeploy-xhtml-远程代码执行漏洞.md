---
title: H3C-iMC智能管理中心 autoDeploy.xhtml 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: H3C-iMC
published: '2024-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z6OFhLQU9XNujiY_JW3zHEYA8zO4ldFL98boSGDwqT21GKdeqAdp7KFq75nyJGoa_BF83swcL6WEi_AViXxmKa_qqLerU5cq45sKtRGNhNyXu0q343syWlNjtDE6Xg
references: []
---

# H3C-iMC智能管理中心 autoDeploy.xhtml 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z6OFhLQU9XNujiY_JW3zHEYA8zO4ldFL98boSGDwqT21GKdeqAdp7KFq75nyJGoa_BF83swcL6WEi_AViXxmKa_qqLerU5cq45sKtRGNhNyXu0q343syWlNjtDE6Xg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：H3C-iMC
- **收录日期**：2024-08-09
- **PoC 状态**：Not yet public

## 描述

H3C-iMC智能管理中心中的 autoDeploy.xhtml 接口存在远程代码执行漏洞。攻击者可以通过构造特定的POST请求，在服务器上执行任意代码。由于接口处理不当，攻击者能够利用这一漏洞执行任意命令，可能导致服务器被完全控制，进而危害系统的安全性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
