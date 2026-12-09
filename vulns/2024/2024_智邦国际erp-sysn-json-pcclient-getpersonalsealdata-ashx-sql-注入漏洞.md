---
title: 智邦国际ERP /SYSN/json/pcclient/GetPersonalSealData.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 智邦国际ERP
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2I7rw5Pt1U07ADNVEJYzHAVyxB2llRr8q3tA5cq7xVOVOm5Y2OCu7xPpi97KP__jU8JGXNaSpgnQL8N0eaF6ZnoBBI23t8jwY3mhYH4uU9NYAVWZGpaFu9ezf-8T2uIRNW3xsPfD
references:
- https://gobysec.net/updates#Zhibang-ENT-MGMT
---

# 智邦国际ERP /SYSN/json/pcclient/GetPersonalSealData.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2I7rw5Pt1U07ADNVEJYzHAVyxB2llRr8q3tA5cq7xVOVOm5Y2OCu7xPpi97KP__jU8JGXNaSpgnQL8N0eaF6ZnoBBI23t8jwY3mhYH4uU9NYAVWZGpaFu9ezf-8T2uIRNW3xsPfD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：智邦国际ERP
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

智邦国际ERP系统是一款综合性的企业资源计划系统，旨在帮助企业实现业务流程的自动化和优化。该系统包括了一系列的功能模块，如财务管理、采购管理、销售管理、库存管理、生产管理等，可以满足企业各方面的需求。智邦国际ERP系统&nbsp;/SYSN/json/pcclient/GetPersonalSealData.ashx 存在SQL注入漏洞，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Zhibang-ENT-MGMT
