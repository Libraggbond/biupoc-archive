---
title: 用友U8Cloud /servlet/~uap/nc.bs.sm.login2.RegisterServlet SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8Cloud
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mrmgWRy4w2jmhLeRbfSkQ0CdZM8Dq6Xth9a--duVrX1QfkBUv_E_tEpsY3yppbeXX4GUnsbCcpOTTLMyJKXKjBsAU5nlaRHzqwDSIFyBskfML0CvJczghcj2iiZmokFG0A
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-nc.bs.sm.login2.RegisterServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2604874.html
- https://juejin.cn/post/7317844669228302371
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-cloud%20RegisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2617323.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E7%94%A8%E5%8F%8Bu8-cloud%20RegisterServlet%20SQL%E6%B3%A8%E5%85%A5.md
- https://stack.chaitin.com/poc/detail/4264
- https://www.ddpoc.com/poc/DVB-2023-5443.html
---

# 用友U8Cloud /servlet/~uap/nc.bs.sm.login2.RegisterServlet SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mrmgWRy4w2jmhLeRbfSkQ0CdZM8Dq6Xth9a--duVrX1QfkBUv_E_tEpsY3yppbeXX4GUnsbCcpOTTLMyJKXKjBsAU5nlaRHzqwDSIFyBskfML0CvJczghcj2iiZmokFG0A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8Cloud
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud 是用友推出的新一代云ERP，主要聚焦成长型、创新型企业，提供企业级云ERP整体解决方案。用友U8Cloud nc.bs.sm.login2.RegisterServlet接口处存在SQL注入漏洞，未授权的攻击者可通过此漏洞获取数据库权限，从而盗取用户数据，造成用户信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-nc.bs.sm.login2.RegisterServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2604874.html
- https://juejin.cn/post/7317844669228302371
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-cloud%20RegisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2617323.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E7%94%A8%E5%8F%8Bu8-cloud%20RegisterServlet%20SQL%E6%B3%A8%E5%85%A5.md
- https://stack.chaitin.com/poc/detail/4264
- https://www.ddpoc.com/poc/DVB-2023-5443.html
