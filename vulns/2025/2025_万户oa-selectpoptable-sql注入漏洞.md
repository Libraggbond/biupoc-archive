---
title: 万户OA selectPopTable SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 万户
product: 万户OA
published: '2025-01-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k8PFpX1HMF76JzYRxiWpWfrIcZ6JBgnp6hbeVwUFEkCmKQPzMw7Vw9uIs3A4j_pF18DwuJymBXwj_5Us0RTYzg
references:
- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectPopTable-sqli.html
- https://www.secevery.com/toBugInfo?id=1878757605906366466
- https://mrxn.net/record/202501
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 万户OA selectPopTable SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k8PFpX1HMF76JzYRxiWpWfrIcZ6JBgnp6hbeVwUFEkCmKQPzMw7Vw9uIs3A4j_pF18DwuJymBXwj_5Us0RTYzg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万户OA
- **收录日期**：2025-01-13
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectPopTable-sqli.html
- https://www.secevery.com/toBugInfo?id=1878757605906366466
- https://mrxn.net/record/202501
- https://github.com/Mr-xn/Penetration_Testing_POC
