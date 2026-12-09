---
title: 万户ezEIP SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 万户
product: 万户ezEIP
published: '2024-10-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sgt8xSKIzmKNO1sU9TGt00_RcxektHExIcdnFU_TkV04NrJ37-aMC-mBJB0vrhPCougpmQ
references: []
---

# 万户ezEIP SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sgt8xSKIzmKNO1sU9TGt00_RcxektHExIcdnFU_TkV04NrJ37-aMC-mBJB0vrhPCougpmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万户ezEIP
- **收录日期**：2024-10-16
- **PoC 状态**：Not yet public

## 描述

万户ezEIP是一种企业资源规划软件，旨在帮助企业管理其各个方面的业务流程。它提供了一套集成的解决方案，涵盖了财务、供应链管理、销售和市场营销、人力资源等各个领域。万户ezEIPproductlist.aspx 接口处存在SQL注入漏洞，攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
