---
title: 金和OA MailTemplates.aspx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA
published: '2025-08-11 10:42:43'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3KWIviTI7seF_7peZyT42hoJtJqI0kUY8uecu5OjYvvG-wFBD-stJlyKLNljV2Pxa4iJoT3FI4EG2CZZBKRFb7Y4Wik
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_MailTemplates.aspx_SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-5869.html
- https://cn-sec.com/archives/2428376.html
- https://blog.csdn.net/qq_36618918/article/details/135410465
- https://blog.csdn.net/luochen2436/article/details/135472695
---

# 金和OA MailTemplates.aspx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3KWIviTI7seF_7peZyT42hoJtJqI0kUY8uecu5OjYvvG-wFBD-stJlyKLNljV2Pxa4iJoT3FI4EG2CZZBKRFb7Y4Wik) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA
- **收录日期**：2025-08-11 10:42:43
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_MailTemplates.aspx_SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-5869.html
- https://cn-sec.com/archives/2428376.html
- https://blog.csdn.net/qq_36618918/article/details/135410465
- https://blog.csdn.net/luochen2436/article/details/135472695
