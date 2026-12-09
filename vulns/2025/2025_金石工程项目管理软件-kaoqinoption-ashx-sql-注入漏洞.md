---
title: 金石工程项目管理软件 KaoQinOption.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: ''
product: 金石工程项目管理软件
published: '2025-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RaTOWzitOai0BDetU0QxvgEPZfn8oXInnQE64HC2DF_tJkwb8t2zzhRQmLIleT1ijC7-_36OPbsL3bpdeP-BlnYngUt6qxTLi3kIitd7onVmu9KA9w5iPEGFFEQ
references:
- https://www.ddpoc.com/DVB-2024-6589.html
- https://www.ddpoc.com/DVB-2021-2664.html
---

# 金石工程项目管理软件 KaoQinOption.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RaTOWzitOai0BDetU0QxvgEPZfn8oXInnQE64HC2DF_tJkwb8t2zzhRQmLIleT1ijC7-_36OPbsL3bpdeP-BlnYngUt6qxTLi3kIitd7onVmu9KA9w5iPEGFFEQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：金石工程项目管理软件
- **收录日期**：2025-11-03
- **PoC 状态**：Not yet public

## 描述

金石工程项目管理软件的/server/KaoQinOption.ashx接口存在SQL时间盲注漏洞，攻击者可通过构造含WAITFOR DELAY的恶意uname参数，利用响应时间差执行时间盲注，窃取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6589.html
- https://www.ddpoc.com/DVB-2021-2664.html
