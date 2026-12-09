---
title: Igenus邮件系统 /login.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: iGENUS邮件系统
published: '2021-08-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XAY3Ib5cXOlieYOAucuJHwHMPsZPYsZb_HbSpO73ILhMmqsoAZYtiwUx-9-YdoWa1POAZcVWMbiDn_WEt786bdFAKPN8riHK
references:
- https://www.ddpoc.com/DVB-2021-2685.html
---

# Igenus邮件系统 /login.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XAY3Ib5cXOlieYOAucuJHwHMPsZPYsZb_HbSpO73ILhMmqsoAZYtiwUx-9-YdoWa1POAZcVWMbiDn_WEt786bdFAKPN8riHK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：iGENUS邮件系统
- **收录日期**：2021-08-10
- **PoC 状态**：Not yet public

## 描述

Igenus邮件系统login.php页面管理员登录时候，当域不存在或者域错误时候会存在SQL注入漏洞，攻击者可以利用该漏洞获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2685.html
