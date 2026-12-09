---
title: 金和OA /jc6/JHSoft.WCF/TEST/GetAttOut SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA
published: '2024-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VQP3lVKKRU8jWNav26xOns4YS8pkqwGk1VBDy_j_lF6JGsUwmIzCxD9c5BaA6ma1JxraMNwt-BHTZFJn5a-_qcQCQtvFskSrJek49aun__9w
references:
- https://gobysec.net/updates#Jinher-OA
---

# 金和OA /jc6/JHSoft.WCF/TEST/GetAttOut SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VQP3lVKKRU8jWNav26xOns4YS8pkqwGk1VBDy_j_lF6JGsUwmIzCxD9c5BaA6ma1JxraMNwt-BHTZFJn5a-_qcQCQtvFskSrJek49aun__9w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA
- **收录日期**：2024-06-28
- **PoC 状态**：Not yet public

## 描述

金和网络是专业信息化服务商,为城市监管部门提供了互联网+监管解决方案,为企事业单位提供组织协同OA系统开发平台,电子政务一体化平台,智慧电商平台等服务。金和OA /jc6/JHSoft.WCF/TEST/GetAttOut&nbsp;存在SQL注入漏洞，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Jinher-OA
