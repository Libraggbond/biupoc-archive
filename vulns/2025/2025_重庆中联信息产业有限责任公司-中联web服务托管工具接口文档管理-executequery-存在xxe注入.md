---
title: 重庆中联信息产业有限责任公司-中联Web服务托管工具接口文档管理 ExecuteQuery 存在XXE注入
cve: ''
severity: 低危
type: XML注入
vendor: ''
product: 中联Web服务托管工具
published: '2025-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IwM06nS37gCmwvXrkpcbgJRwOjFvSxeOcN5-O17petjp1qUq0svAdmCVdpr6dkuZHqE2kz-hIy5hHbbpZbLvpbimUI7alr238_lgxjXkZ7w5pNp_63p5KwLXBLDKgkE55q7CH_Pj04yKBf5wkIs2NWFFmO3I0zGmqqBjLgW_BeM_aTmp5Bc09dE729MolVCn
references:
- https://ddpoc.com/DVB-2025-10380.html
---

# 重庆中联信息产业有限责任公司-中联Web服务托管工具接口文档管理 ExecuteQuery 存在XXE注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IwM06nS37gCmwvXrkpcbgJRwOjFvSxeOcN5-O17petjp1qUq0svAdmCVdpr6dkuZHqE2kz-hIy5hHbbpZbLvpbimUI7alr238_lgxjXkZ7w5pNp_63p5KwLXBLDKgkE55q7CH_Pj04yKBf5wkIs2NWFFmO3I0zGmqqBjLgW_BeM_aTmp5Bc09dE729MolVCn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XML注入
- **影响产品**：中联Web服务托管工具
- **收录日期**：2025-11-26
- **PoC 状态**：Not yet public

## 描述

该漏洞通过 DBContextSOAP.asmx的ExecuteNonQuery接口产生XXE注入，攻击者可获取服务器敏感信息内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10380.html
