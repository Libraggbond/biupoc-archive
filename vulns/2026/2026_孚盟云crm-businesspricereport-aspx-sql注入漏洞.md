---
title: 孚盟云CRM BusinessPriceReport.aspx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ugIO2xj7ASQ30-vdBoiiui4Eedg6ajSrUOL1mC1jpEp0h0LeaG78BjlxUEq2yH5OU6zddmwQckrTpwNAMfVW8l-UwSb5y5Nw2UnjNM0Nl_I
references:
- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusinessPriceReport-sqli.html
- https://www.gm7.org/archives/101504
- https://cn-sec.com/archives/5236010.html
- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusiPriceOkPrint-sqli.html
- https://www.gm7.org/archives/101821
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 孚盟云CRM BusinessPriceReport.aspx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ugIO2xj7ASQ30-vdBoiiui4Eedg6ajSrUOL1mC1jpEp0h0LeaG78BjlxUEq2yH5OU6zddmwQckrTpwNAMfVW8l-UwSb5y5Nw2UnjNM0Nl_I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

孚盟云BusinessPriceReport.aspx接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用SQL注入漏洞获取数据库中的信息(例如，管理员后台密码、站点的用户个人信息)之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusinessPriceReport-sqli.html
- https://www.gm7.org/archives/101504
- https://cn-sec.com/archives/5236010.html
- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusiPriceOkPrint-sqli.html
- https://www.gm7.org/archives/101821
- https://github.com/Mr-xn/Penetration_Testing_POC
