---
title: 用友NC registerServlet JNDI远程代码执行漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: 用友
product: 用友NC
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TOgls9CbkqIoLr5H326FitTAcMLnw-6KM68wznG4pv2zwR0YnOyDv4zbvy6LzwE9XKzhtfT5uDKUM6vdDerAY_zIcn7uEDJzcp6-CeDNrNQ
references:
- https://blog.csdn.net/qq_44905116/article/details/140430079
- https://ddpoc.com/DVB-2024-7090.html
- https://rivers.chaitin.cn/blog/cq94eap0lnechd24358g
- https://cn-sec.com/archives/2739693.html
- https://www.cnblogs.com/spmonkey/p/18013576
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FregisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8JNDI%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/k3ppf0r/2024-PocLib
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FregisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8JNDI%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://doc.mbalib.com/view/69e17b2551aa74bd58dff88b966db098.html
---

# 用友NC registerServlet JNDI远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TOgls9CbkqIoLr5H326FitTAcMLnw-6KM68wznG4pv2zwR0YnOyDv4zbvy6LzwE9XKzhtfT5uDKUM6vdDerAY_zIcn7uEDJzcp6-CeDNrNQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：用友NC
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

用友NC存在远程代码执行漏洞，此漏洞是程序对用户输入registerServlet的数据缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_44905116/article/details/140430079
- https://ddpoc.com/DVB-2024-7090.html
- https://rivers.chaitin.cn/blog/cq94eap0lnechd24358g
- https://cn-sec.com/archives/2739693.html
- https://www.cnblogs.com/spmonkey/p/18013576
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FregisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8JNDI%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/k3ppf0r/2024-PocLib
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FregisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8JNDI%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://doc.mbalib.com/view/69e17b2551aa74bd58dff88b966db098.html
