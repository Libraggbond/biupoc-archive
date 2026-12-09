---
title: Interlib图书馆集群管理系统 sendMessage SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Interlib
published: '2024-09-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hBMgjKcl9YN8h1AGoCS-_4tEnFHKAW3Xqs87dJ_2L2ydRkjTbrvVg4vZdsRmJTZnNKJbEaF7f361JMfcbPuo1T1jolIyl2z5j9SmpmKlELle-pdmrggKf9P9
references:
- https://stack.chaitin.com/vuldb/detail/24c45bc9-43f2-439d-934c-ed82bb28293e
---

# Interlib图书馆集群管理系统 sendMessage SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hBMgjKcl9YN8h1AGoCS-_4tEnFHKAW3Xqs87dJ_2L2ydRkjTbrvVg4vZdsRmJTZnNKJbEaF7f361JMfcbPuo1T1jolIyl2z5j9SmpmKlELle-pdmrggKf9P9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Interlib
- **收录日期**：2024-09-24
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/24c45bc9-43f2-439d-934c-ed82bb28293e
