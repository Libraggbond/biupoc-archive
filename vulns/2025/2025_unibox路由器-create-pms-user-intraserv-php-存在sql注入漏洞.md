---
title: Unibox路由器 create_pms_user_intraserv.php 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Unibox路由器
published: '2025-05-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U2iG0KkNj6hr-FkF7SePGLRSs7GpvJCAYKE8N9E1bChbVkI9zaDabmKlRD8EZ5FhM4ATmCLw1O2ro7sILRygf6xNSHMaDOfp31Q6H-Fmpfnivenq72iANTwgkMUuhg
references:
- https://www.ddpoc.com/DVB-2025-9171.html
---

# Unibox路由器 create_pms_user_intraserv.php 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U2iG0KkNj6hr-FkF7SePGLRSs7GpvJCAYKE8N9E1bChbVkI9zaDabmKlRD8EZ5FhM4ATmCLw1O2ro7sILRygf6xNSHMaDOfp31Q6H-Fmpfnivenq72iANTwgkMUuhg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Unibox路由器
- **收录日期**：2025-05-20
- **PoC 状态**：Not yet public

## 描述

Unibox路由器的create_pms_user_intraserv.php文件存在SQL注入漏洞，攻击者能够通过构造特殊的HTTP请求参数注入恶意SQL代码，从而绕过身份验证、窃取数据库中的敏感信息或直接获取路由器控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9171.html
