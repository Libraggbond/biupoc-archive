---
title: 用友 U8Cloud QuerySoapServlet XXE注入漏洞
cve: ''
severity: 中危
type: XXE
vendor: 用友
product: 用友U8+
published: '2025-01-07 18:43:31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d99p_tUe7UhhjT2XqADuWBzEFkVXI_6R72WifNEOcZ8IAzZO3yZsMC6bKv_PUNQeRqf5-K99nnEUw1iXj78NR2Vai7XQAERM
references:
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://www.secevery.com/toBugInfo?id=1876583278414970882
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9FXChangeServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2746969.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/2416894.html
---

# 用友 U8Cloud QuerySoapServlet XXE注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d99p_tUe7UhhjT2XqADuWBzEFkVXI_6R72WifNEOcZ8IAzZO3yZsMC6bKv_PUNQeRqf5-K99nnEUw1iXj78NR2Vai7XQAERM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：用友U8+
- **收录日期**：2025-01-07 18:43:31
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://www.secevery.com/toBugInfo?id=1876583278414970882
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9FXChangeServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2746969.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/2416894.html
