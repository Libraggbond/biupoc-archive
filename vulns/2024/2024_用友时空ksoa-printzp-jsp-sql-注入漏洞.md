---
title: 用友时空KSOA PrintZP.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2024
vendor: 用友
product: 用友时空KSOA
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pUVzCT76eWCLPAw2pJaUnF5CsOK9mWGEwQpraiRi1LB5R2Ut3wvJGDT5tdzBG39633e9a0Bm1NuXQTyzDF4b9G2tynhh7qsd
references: []
---

# 用友时空KSOA PrintZP.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pUVzCT76eWCLPAw2pJaUnF5CsOK9mWGEwQpraiRi1LB5R2Ut3wvJGDT5tdzBG39633e9a0Bm1NuXQTyzDF4b9G2tynhh7qsd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2024
- **影响产品**：用友时空KSOA
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

用友时空 KSOA 是建立在 SOA 理念指导下研发的新一代产品，是根据流通企业前沿的 IT 需求推出的统一的IT基础架构，它可以让流通企业各个时期建立的 IT 系统之间彼此轻松对话。用友时空KSOA系统 PrintZP.jsp接口处存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
