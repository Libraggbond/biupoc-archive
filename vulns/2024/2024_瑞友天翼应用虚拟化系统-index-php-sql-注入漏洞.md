---
title: 瑞友天翼应用虚拟化系统 /index.php SQL 注入漏洞
cve: ''
severity: 严重
type: 文件上传,SQL注入
vendor: 瑞友天翼
product: 瑞友天翼应用虚拟化系统
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GacIN9zm79Y2snJbOLUBzd210mEA8T3LCY8yGOZZfDT0eYQGm5mS4E7nodnePsYzUHboZy6NMpwq-GimVHYf_iprCiX6tRhL758ivIPDKAAhTVEIsLRP9A
references:
- https://gobysec.net/updates#Ruiyou-Tianyi-App-Virtualization-Delivery-Platform
---

# 瑞友天翼应用虚拟化系统 /index.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GacIN9zm79Y2snJbOLUBzd210mEA8T3LCY8yGOZZfDT0eYQGm5mS4E7nodnePsYzUHboZy6NMpwq-GimVHYf_iprCiX6tRhL758ivIPDKAAhTVEIsLRP9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,SQL注入
- **影响产品**：瑞友天翼应用虚拟化系统
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

瑞友天翼应用虚拟化系统是基于服务器计算(Server-based Computing)架构的应用虚拟化平台。它将用户 各种应用软件(ERP/OA/CRM...)集中部署在瑞友天翼服务器(群)上，客户端通过 WEB 即可快速安全的访问经服务器上授权 的应用软件，实现集中应用、远程接入、协同办公等，从而为用户打造集中、便捷、安全、高效的虚拟化支撑平台。瑞友天翼应用虚拟化系统 /index.php 路径下存在SQL注入漏洞，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Ruiyou-Tianyi-App-Virtualization-Delivery-Platform
