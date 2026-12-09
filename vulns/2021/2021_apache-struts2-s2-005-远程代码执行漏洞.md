---
title: Apache Struts2(S2-005)远程代码执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: apache
product: Apache Struts2
published: '2021-08-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OZ-mXSH2HbgGxmE-XrsA9zdYOKrooYigz_88BOIMirtHtXJPduhywRmxpPG_RSZsxhZ05FNgCDA0DQRD18rIsX5GxPKkgc7J1A
references:
- https://www.ddpoc.com/DVB-2021-2653.html
---

# Apache Struts2(S2-005)远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OZ-mXSH2HbgGxmE-XrsA9zdYOKrooYigz_88BOIMirtHtXJPduhywRmxpPG_RSZsxhZ05FNgCDA0DQRD18rIsX5GxPKkgc7J1A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Apache Struts2
- **收录日期**：2021-08-03
- **PoC 状态**：Not yet public

## 描述

s2-005漏洞的起源源于S2-003(受影响版本: 低于Struts2.0.12)，struts2会将http的每个参数名解析为OGNL语句执行(可理解为java代码)。OGNL表达式通过#来访问struts的对象，struts框架通过过滤#字符防止安全问题，然而通过unicode编码(\u0023)或8进制(\43)即绕过了安全限制，执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2653.html
