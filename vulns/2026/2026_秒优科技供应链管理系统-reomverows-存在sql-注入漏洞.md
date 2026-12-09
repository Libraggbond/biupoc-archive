---
title: 秒优科技供应链管理系统 ReomveRows 存在SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 秒优科技供应链管理系统
published: '2026-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PyvdzFNvWjTWV9wNV7_am1WIrsVjGfPwn-Ukalg1OreVcMI5SMXxehyvT1uF4IdcJjAA_Oi2DS6kKmjkCHarTyClDqp5bAcMPE1AVVg16CQyLYeTO8VsMLJP6dhehQ
references:
- https://ddpoc.com/DVB-2026-11150.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80-%E4%BE%9B%E5%BA%94%E9%93%BE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdoAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3520099.html
- https://www.ddpoc.com/DVB-2024-8612.html
- https://ddpoc.com/
---

# 秒优科技供应链管理系统 ReomveRows 存在SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PyvdzFNvWjTWV9wNV7_am1WIrsVjGfPwn-Ukalg1OreVcMI5SMXxehyvT1uF4IdcJjAA_Oi2DS6kKmjkCHarTyClDqp5bAcMPE1AVVg16CQyLYeTO8VsMLJP6dhehQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：秒优科技供应链管理系统
- **收录日期**：2026-04-24
- **PoC 状态**：Not yet public

## 描述

秒优科技供应链管理系统 ReomveRows 存在SQL注入漏洞，攻击者可通过id参数构造恶意的SQL语句，利用CAST函数进行基于错误的SQL注入，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-11150.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80-%E4%BE%9B%E5%BA%94%E9%93%BE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdoAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3520099.html
- https://www.ddpoc.com/DVB-2024-8612.html
- https://ddpoc.com/
