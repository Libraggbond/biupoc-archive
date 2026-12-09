---
title: IBM Informix Web DataBlade SQL查询语句HTML条目自动解码漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: IBM Informix Web DataBlade
published: '2002-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/23NoCI6X5KDINB5U5KxMB-x3j0AdszDLUJX9brJchduIMDHWtH2IVwKTWroL3pEc_FWiOwzypfMcsrqFj1mlAhqie5n0I9LUIiFLf_F61VEUJ_4TuaE4hJhfBhuU5U3TMg
references: []
---

# IBM Informix Web DataBlade SQL查询语句HTML条目自动解码漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/23NoCI6X5KDINB5U5KxMB-x3j0AdszDLUJX9brJchduIMDHWtH2IVwKTWroL3pEc_FWiOwzypfMcsrqFj1mlAhqie5n0I9LUIiFLf_F61VEUJ_4TuaE4hJhfBhuU5U3TMg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：IBM Informix Web DataBlade
- **收录日期**：2002-07-03
- **PoC 状态**：Not yet public

## 描述

Informix是由IBM发布和维护的企业级数据库产品，其中Informix Web DataBlade是连接Informix数据库和Web服务器的接口。 Informix Web DataBlade在对HTML编码的字符串处理存在漏洞，可导致远程攻击者以informax进程执行任意SQL查询语句，造成数据库破坏等攻击。 HTML编码的字符串当使用在SQL查询中会自动解码，开发者一般会使用$(WEBUNHTML)来检查所有用户输入，WDB会使用$(WEBUNHTML)函数来转换<>"&字符为HTML条目，当转化后的字符串传递给SQL查询时会提高安全性，但是如果提交的HTML编码包含一个双引用(double quote)，$(WEBUNHTML)函数就会检查失败而导致任意SQL代码可执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
