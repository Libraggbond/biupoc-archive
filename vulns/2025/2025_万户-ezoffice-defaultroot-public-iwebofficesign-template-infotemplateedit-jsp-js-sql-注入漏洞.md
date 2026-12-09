---
title: 万户 ezOFFICE /defaultroot/public/iWebOfficeSign/Template/InfoTemplateEdit.jsp;.js SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 万户
product: 万户ezOFFICE
published: '2025-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ygKWKBfy0eqPPSg-OJcoUaKQ3uwMu1rvkK1L1Sg1UbZtSsFZTg-aLDVtdbGOkxP2RwzVxDpiNKjzxHZrXviSxD3SD4YGdns9QO4OtdLsRiyl9NzwfcMbSwgLZt7cxNihlzgJGJWMAdXkNp6RYe_rSTmhZIQBJz4
references:
- https://cn-sec.com/archives/26934.html
- https://www.cnblogs.com/pursue-security/p/17764549.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3SendFileCheckTemplateEdit.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2480075.html
- https://blog.csdn.net/qq_33608000/article/details/136642212
---

# 万户 ezOFFICE /defaultroot/public/iWebOfficeSign/Template/InfoTemplateEdit.jsp;.js SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ygKWKBfy0eqPPSg-OJcoUaKQ3uwMu1rvkK1L1Sg1UbZtSsFZTg-aLDVtdbGOkxP2RwzVxDpiNKjzxHZrXviSxD3SD4YGdns9QO4OtdLsRiyl9NzwfcMbSwgLZt7cxNihlzgJGJWMAdXkNp6RYe_rSTmhZIQBJz4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：万户ezOFFICE
- **收录日期**：2025-02-14
- **PoC 状态**：Not yet public

## 描述

万户OA ezoffice 是万户网络推出的一款中高端市场的 OA 协同办公软件产品，提供统一的基础管理平台，实现用户数据统一管理、权限分配和身份认证。该漏洞存在于 /defaultroot/public/iWebOfficeSign/Template/InfoTemplateEdit.jsp;.js 接口中，未授权的攻击者可以通过 SQL 注入获取数据库权限，进一步利用可能获取服务器权限，导致敏感信息泄露和系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/26934.html
- https://www.cnblogs.com/pursue-security/p/17764549.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3SendFileCheckTemplateEdit.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2480075.html
- https://blog.csdn.net/qq_33608000/article/details/136642212
