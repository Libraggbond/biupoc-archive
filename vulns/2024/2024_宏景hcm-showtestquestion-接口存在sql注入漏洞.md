---
title: 宏景HCM-showtestquestion 接口存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景HCM
published: '2024-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/50wQR8lEprS5Ip3R8CHNMq-4ojEFQjKj-t8qahgfBXCMVC0b8I8-KlUN_cYlTud9nT5Re6iMD440xEjRMUZxbp1sZROqkfhxR-p6kllk_Q
references:
- https://www.ddpoc.com/DVB-2024-7388.html
---

# 宏景HCM-showtestquestion 接口存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/50wQR8lEprS5Ip3R8CHNMq-4ojEFQjKj-t8qahgfBXCMVC0b8I8-KlUN_cYlTud9nT5Re6iMD440xEjRMUZxbp1sZROqkfhxR-p6kllk_Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景HCM
- **收录日期**：2024-07-03
- **PoC 状态**：Not yet public

## 描述

宏景人力资源管理系统是一款由宏景软件研发的系统。宏景HCM-downlawbase接口存在SQL注入漏洞，未经过身份认证的远程攻击者可利用此漏洞执行任意SQL指令，从而窃取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7388.html
