---
title: 金和OA C6 /C6/Jhsoft.Web.Mail/MailTemplates.aspx/ SQL 注入漏洞
cve: ''
severity: 严重
type: AI,两高一弱2025,SQL注入
vendor: 金和
product: 金和OA
published: '2025-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dy5xEpQsl9JOkmnZFpeFDjrz4dU4KjMvS8-yUwMoYZy-Pz_UCKEAqboFjuoxgGgaqsPUS1oQvh50vP_1dXDkDMJIcpyzkLuRRJdPkpgNuQ-FA2VD_eU-bgLcAQ
references:
- https://cn-sec.com/archives/2428376.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_MailTemplates.aspx_SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-5869.html
- https://blog.csdn.net/qq_36618918/article/details/135410465
- https://hardware.clicksun.cn/mis/bbs/showapp.asp?id=33001
---

# 金和OA C6 /C6/Jhsoft.Web.Mail/MailTemplates.aspx/ SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dy5xEpQsl9JOkmnZFpeFDjrz4dU4KjMvS8-yUwMoYZy-Pz_UCKEAqboFjuoxgGgaqsPUS1oQvh50vP_1dXDkDMJIcpyzkLuRRJdPkpgNuQ-FA2VD_eU-bgLcAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,两高一弱2025,SQL注入
- **影响产品**：金和OA
- **收录日期**：2025-07-18
- **PoC 状态**：Not yet public

## 描述

金和 OA C6 存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，利用该漏洞获取数据库中的敏感信息，可能导致数据泄露、篡改或系统被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2428376.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_MailTemplates.aspx_SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-5869.html
- https://blog.csdn.net/qq_36618918/article/details/135410465
- https://hardware.clicksun.cn/mis/bbs/showapp.asp?id=33001
