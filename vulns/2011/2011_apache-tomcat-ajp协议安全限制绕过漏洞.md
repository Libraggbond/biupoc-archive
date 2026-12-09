---
title: Apache Tomcat AJP协议安全限制绕过漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: apache
product: Apache Tomcat
published: '2011-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RFSaUBFRxHE5-SL1i8tQphQwBqZCwZH1mYM9v7KXKiXr2s7pKRlRkVUe49y4MwHNuhgzbUp-wAYmAydG6EGj22Pw98biqDegDH4
references: []
---

# Apache Tomcat AJP协议安全限制绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RFSaUBFRxHE5-SL1i8tQphQwBqZCwZH1mYM9v7KXKiXr2s7pKRlRkVUe49y4MwHNuhgzbUp-wAYmAydG6EGj22Pw98biqDegDH4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Apache Tomcat
- **收录日期**：2011-09-01
- **PoC 状态**：Not yet public

## 描述

Apache Apache Tomcat是美国阿帕奇（Apache）软件基金会下属的Jakarta项目的一款轻量级Web应用服务器，它主要用于开发和调试JSP程序，适用于中小型系统。Tomcat在AJP协议的实现上存在安全限制绕过漏洞。此漏洞源于Apache Tomcat错误处理了某些请求，可被利用注入任意AJP消息并泄露敏感信息或绕过身份验证机制。成功利用需要不使用org.apache.jk.server.JkCoyoteHandler AJP连接器，接受POST请求，不处理请求主体。远程攻击者可利用此漏洞绕过某些安全限制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
