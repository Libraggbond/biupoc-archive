---
title: 易宝OA GetUDEFStreamID SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 易宝
product: 易宝OA
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mqJ3lkSPLD08PoBKTUkmlDUKOQ7iXotW5s8kNB3S30Wdyqxg0hE8c6qzIx6VBS0sJNgu5ziwoW7oZoKN2lfk6UblpQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%93%E5%AE%9DOA/%E6%98%93%E5%AE%9DOA-GetUDEFStreamID%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1872242181404409857
- https://www.ddpoc.com/DVB-2024-8592.html
- https://cn-sec.com/archives/3556289.html
- https://cn-sec.com/archives/3478167.html
---

# 易宝OA GetUDEFStreamID SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mqJ3lkSPLD08PoBKTUkmlDUKOQ7iXotW5s8kNB3S30Wdyqxg0hE8c6qzIx6VBS0sJNgu5ziwoW7oZoKN2lfk6UblpQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：易宝OA
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%93%E5%AE%9DOA/%E6%98%93%E5%AE%9DOA-GetUDEFStreamID%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1872242181404409857
- https://www.ddpoc.com/DVB-2024-8592.html
- https://cn-sec.com/archives/3556289.html
- https://cn-sec.com/archives/3478167.html
