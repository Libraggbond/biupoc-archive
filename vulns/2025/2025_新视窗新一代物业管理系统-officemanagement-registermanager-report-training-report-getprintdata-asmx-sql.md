---
title: 新视窗新一代物业管理系统 /OfficeManagement/RegisterManager/Report/Training/Report/GetprintData.asmx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 新视窗新一代物业管理系统
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b3bCRwi9u1x9Otz8tO69uJulaO-vwg8FOO9WdPGpGz185ESO0_gCu5ADAF08XnJ_whWnRr5ZAG0r6Etr9Aw_gUAsmnAQXqIByEf6LJnEyKdbzivJcKg7Gf0fkMl684mkTImO6njhtXCs2Dpl_kAKFnW7uDLlctO9vjmjAXzxjw8_vsEUADzHj1E36nSkjL6R9g
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetCertificateInfoByStudentId%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 新视窗新一代物业管理系统 /OfficeManagement/RegisterManager/Report/Training/Report/GetprintData.asmx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b3bCRwi9u1x9Otz8tO69uJulaO-vwg8FOO9WdPGpGz185ESO0_gCu5ADAF08XnJ_whWnRr5ZAG0r6Etr9Aw_gUAsmnAQXqIByEf6LJnEyKdbzivJcKg7Gf0fkMl684mkTImO6njhtXCs2Dpl_kAKFnW7uDLlctO9vjmjAXzxjw8_vsEUADzHj1E36nSkjL6R9g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：新视窗新一代物业管理系统
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

新视窗新一代物业管理系统存在SQL注入漏洞，攻击者可以通过向/OfficeManagement/RegisterManager/Report/Training/Report/GetprintData.asmx接口发送特制的SQL语句，获取数据库中的敏感信息。该漏洞可能导致数据泄露、篡改或系统被进一步攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetCertificateInfoByStudentId%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
