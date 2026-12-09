---
title: 理正企业综合管理系统 /ajax/LeadingMIS.CommonModel.CommonExpand.Common.AjaxExpand.LeadingMIS.CommonModel.CommonExpand.Common.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 理正企业综合管理系统
published: '2025-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ukav62iezM074kWO427D8UZt3M8uTeFisSwzn3LNzqTOJAqvtLvaNvc0CwXEtXgc3cN4_G4nv17I46hglkFrf2xZ3K7_i4RP5YDAFMsqVVrsngt0lQOfe8I0xwTLgWu_-VqBQ-eNQWdIx82pW1k14GXTE2gjFrA34_paOIKi
references:
- https://www.ddpoc.com/DVB-2024-6669.html
- https://nosec.org/m/share/5889.html
---

# 理正企业综合管理系统 /ajax/LeadingMIS.CommonModel.CommonExpand.Common.AjaxExpand.LeadingMIS.CommonModel.CommonExpand.Common.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ukav62iezM074kWO427D8UZt3M8uTeFisSwzn3LNzqTOJAqvtLvaNvc0CwXEtXgc3cN4_G4nv17I46hglkFrf2xZ3K7_i4RP5YDAFMsqVVrsngt0lQOfe8I0xwTLgWu_-VqBQ-eNQWdIx82pW1k14GXTE2gjFrA34_paOIKi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：理正企业综合管理系统
- **收录日期**：2025-08-29
- **PoC 状态**：Not yet public

## 描述

理正企业综合管理系统存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句发送至系统的GetSelectSingleResult接口，执行任意SQL查询，进而可能导致敏感数据泄露或数据库被篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6669.html
- https://nosec.org/m/share/5889.html
