---
title: web service监控-未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: webservice
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rmbqWyvvlzhxKnl3tZDlxwUBqDjwRnZJDTyzWhaTh_ub8QG9nm_g02PyWyou1Nr2jvY1KEEyg0EZIER2
references:
- https://www.ddpoc.com/DVB-2021-1650.html
---

# web service监控-未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rmbqWyvvlzhxKnl3tZDlxwUBqDjwRnZJDTyzWhaTh_ub8QG9nm_g02PyWyou1Nr2jvY1KEEyg0EZIER2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：webservice
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】web service监控 【漏洞描述】攻击者可直接下载用户的相关信息，包括网站的绝对路径、用户的登录名、密码、真实姓名、身份证号、电话号码、邮箱、QQ号等。攻击者通过构造特殊URL地址，触发系统web应用程序报错，在回显内容中，获取网站敏感信息。攻击者利用泄漏的敏感信息，获取网站服务器web路径，为进一步攻击提供帮助。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1650.html
