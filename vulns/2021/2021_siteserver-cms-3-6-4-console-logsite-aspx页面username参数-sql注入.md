---
title: siteserver CMS 3.6.4 console_logSite.aspx页面UserName参数-SQL注入
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: SiteServer CMS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LEpLrY_-ex2kUBSoNM3uJX3PCyjzHT7dmgCQcLRj6Qv50rx-0bk2PHOEj9FQCAMrXxBo4zCpIo0Llt83asxr2BzatyfXXoQ91Vw7RUba1RQxZz7AkkjIEAaJiNA8bQ
references:
- https://www.ddpoc.com/DVB-2021-1457.html
---

# siteserver CMS 3.6.4 console_logSite.aspx页面UserName参数-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LEpLrY_-ex2kUBSoNM3uJX3PCyjzHT7dmgCQcLRj6Qv50rx-0bk2PHOEj9FQCAMrXxBo4zCpIo0Llt83asxr2BzatyfXXoQ91Vw7RUba1RQxZz7AkkjIEAaJiNA8bQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：SiteServer CMS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】SiteServer CMS 【涉及版本】3.6.4 【漏洞描述】该应用console_logSite.aspx文件UserName参数存在sql注入，会导致黑客可以直接执行SQL语句，从而控制整个服务器：获取数据、修改数据、删除数据等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1457.html
