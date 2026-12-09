---
title: 金和OA C6 GetSqlData.aspx 前台SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入,命令执行,HW-2023
vendor: 金和
product: 金和OA
published: '2024-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vT4D7zTfy0BffWtePFxRvCo64oDlBIalwBJpmdW7uZOSTALM0RieGvNzEH7vMAqBJi7jrq-BtnR2O1vhCCtxx138JCDGrdavcyhuVg
references:
- https://gobysec.net/updates#Jinhe
---

# 金和OA C6 GetSqlData.aspx 前台SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vT4D7zTfy0BffWtePFxRvCo64oDlBIalwBJpmdW7uZOSTALM0RieGvNzEH7vMAqBJi7jrq-BtnR2O1vhCCtxx138JCDGrdavcyhuVg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,命令执行,HW-2023
- **影响产品**：金和OA
- **收录日期**：2024-07-10
- **PoC 状态**：Not yet public

## 描述

金和数字化智能办公平台（简称JC6）是一款结合了人工智能技术的数字化办公平台，为企业带来了智能化的办公体验和全面的数字化转型支持。同时符合国家信创认证标准，支持组织数字化转型，实现业务流程的数字化、智能化和协同化，提高企业竞争力。金和OA C6 GetSqlData.aspx 存在SQL注入漏洞，攻击者利用该漏洞可以执行任意sql语句获取数据库信息、执行系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Jinhe
