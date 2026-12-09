---
title: H2 database Console login.jsp 未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: H2 database Console
published: '2021-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nhTb3yYmXorL5XZiJPN7SQd4P1NtxBPsUc3DxEbrPALzoKksPP91196aA80xzd7k0bW2TtyQG84oMQxn3k7LKK6sxKKfWg
references:
- https://www.ddpoc.com/DVB-2021-3016.html
---

# H2 database Console login.jsp 未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nhTb3yYmXorL5XZiJPN7SQd4P1NtxBPsUc3DxEbrPALzoKksPP91196aA80xzd7k0bW2TtyQG84oMQxn3k7LKK6sxKKfWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：H2 database Console
- **收录日期**：2021-11-15
- **PoC 状态**：Not yet public

## 描述

h2 database 是一个开源免费的Java SQL数据库，自带一个Web管理页面，可以进行JNDI注入攻击，最终通过远程加载恶意exp进行权限控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3016.html
