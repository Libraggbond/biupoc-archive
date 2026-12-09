---
title: CPAS审计管理系统 getCurserIfAllowLogin 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: CPASSystem
published: '2024-12-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nPy1SWVpM0D8-UbYycYkhj3gFcb6FBSFFzWLecwz_hqoGFE6DBRjxf4sqq7oncdEVYyGy7mSolDJdjzmtDlNi20uve_gm5YrPt49AxGF0ThcQeXRPFxmJXKaApgl
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%8C%97%E4%BA%AC%E5%8F%8B%E6%95%B0%E8%81%9A%E7%A7%91%E6%8A%80/CPAS%E5%AE%A1%E8%AE%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FgetCurserIfAllowLogin%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8647.html
- https://cn-sec.com/archives/3594975.html
- https://6cloudtech.com/portal/article/index/id/1471.html
- https://blog.csdn.net/qq_41904294/category_12845133.html
- https://blog.csdn.net/weixin_48539059
- https://s4e.io/tools/cpas-management-system-sql-injection
---

# CPAS审计管理系统 getCurserIfAllowLogin 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nPy1SWVpM0D8-UbYycYkhj3gFcb6FBSFFzWLecwz_hqoGFE6DBRjxf4sqq7oncdEVYyGy7mSolDJdjzmtDlNi20uve_gm5YrPt49AxGF0ThcQeXRPFxmJXKaApgl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：CPASSystem
- **收录日期**：2024-12-25
- **PoC 状态**：Not yet public

## 描述

北京用友审计软件有限公司是由用友网络科技股份有限公司投资控股，专门致力于提供风险管理、内控评价、税务稽查及审计信息化软件产品、解决方案、管理咨询及技术服务的供应商，是用友集团产业布局中重要组成部分。北京友数聚科技有限公司CPAS审计管理系统V4存在SQL注入漏洞，攻击者可以通过该漏洞获取服务器敏敏感文件信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%8C%97%E4%BA%AC%E5%8F%8B%E6%95%B0%E8%81%9A%E7%A7%91%E6%8A%80/CPAS%E5%AE%A1%E8%AE%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FgetCurserIfAllowLogin%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8647.html
- https://cn-sec.com/archives/3594975.html
- https://6cloudtech.com/portal/article/index/id/1471.html
- https://blog.csdn.net/qq_41904294/category_12845133.html
- https://blog.csdn.net/weixin_48539059
- https://s4e.io/tools/cpas-management-system-sql-injection
