---
title: Openfire /login.jsp 路径存在 URL重定向
cve: ''
severity: 低危
type: URL跳转
vendor: igniterealtime
product: Openfire
published: '2009-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8SpvdrXQ4_WAtZCew2gOaPa_Zl5OJO-BynEvCz1zmvaJtv2bwi9F97u_jbL-aNpOKnwc2mW6Yg13SuAnCpjdDTIayEA4kIm5
references: []
---

# Openfire /login.jsp 路径存在 URL重定向

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8SpvdrXQ4_WAtZCew2gOaPa_Zl5OJO-BynEvCz1zmvaJtv2bwi9F97u_jbL-aNpOKnwc2mW6Yg13SuAnCpjdDTIayEA4kIm5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：URL跳转
- **影响产品**：Openfire
- **收录日期**：2009-03-24
- **PoC 状态**：Not yet public

## 描述

Openfire是一种用Java编写的可扩展通讯和表示协议(Extensible Messaging and Presence Protocol (XMPP))服务器Openfire 3.6.0a版本及其早期版本的login.jsp中存在公开重定向漏洞。远程攻击者可以借助url参数，重新把用户定向至任意网络站点并执行钓鱼攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
