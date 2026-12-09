---
title: EmpireCMS手机插件list.php页面classid参数-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: EmpireCMS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SDUquehfidWC3Q-lEu3SNy_RnF5oIsEi8zX9LYvHRhl-HCSXbUoE7POvHu1FNHwCU5e6tg8xPxToxI3DIcQXUH57ElvwNiSPP1JVwuW64MmufDmPFQ
references:
- https://www.ddpoc.com/DVB-2021-220.html
---

# EmpireCMS手机插件list.php页面classid参数-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SDUquehfidWC3Q-lEu3SNy_RnF5oIsEi8zX9LYvHRhl-HCSXbUoE7POvHu1FNHwCU5e6tg8xPxToxI3DIcQXUH57ElvwNiSPP1JVwuW64MmufDmPFQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：EmpireCMS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】EmpireCMS 【涉及版本】 EmpireCMS 7.5 【漏洞描述】 通过7.5中的EmpireCMS中的admin \ db \DoSql.php，远程攻击者可以通过SQL注入执行任意PHP代码，该注入使用SELECT INTO OUTFILE语句中对admin /admin.php的.php文件名。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-220.html
