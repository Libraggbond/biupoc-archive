---
title: 孚盟云CRM BusiPriceOkPrint.aspx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_OaRo6PgRfEhS7Jewgv0sjweg2NSLvZgdc8gZckEFWPBBahb7Xkht4TlSgYt04NzLPtXAVA5_0qQiEIgmvUNLTSSFy0Z8nH-s9lB
references:
- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusiPriceOkPrint-sqli.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://www.secevery.com/toBugInfo?id=1876575729678598146
- https://mrxn.net/jswz/metasoft-mcc_login-workerid-sqli.html
---

# 孚盟云CRM BusiPriceOkPrint.aspx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_OaRo6PgRfEhS7Jewgv0sjweg2NSLvZgdc8gZckEFWPBBahb7Xkht4TlSgYt04NzLPtXAVA5_0qQiEIgmvUNLTSSFy0Z8nH-s9lB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

孚盟云BusiPriceOkPrint.aspx接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用SQL注入漏洞获取数据库中的信息(例如，管理员后台密码、站点的用户个人信息)之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusiPriceOkPrint-sqli.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://www.secevery.com/toBugInfo?id=1876575729678598146
- https://mrxn.net/jswz/metasoft-mcc_login-workerid-sqli.html
