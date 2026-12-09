---
title: FH-Admin 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: FH-Admin
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SXaaBN1CYOXQXcevgXXNkilXi3jjDwMnZ9p34M314w90Ddk6DM1_lMCLswdIcovPNWMKBtp0QwlxjunZ
references:
- https://www.secevery.com/toBugInfo?id=1867417886295638018
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/FH%20Admin/FH%20Admin%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://blog.csdn.net/kelenwait/article/details/118199041
---

# FH-Admin 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SXaaBN1CYOXQXcevgXXNkilXi3jjDwMnZ9p34M314w90Ddk6DM1_lMCLswdIcovPNWMKBtp0QwlxjunZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：FH-Admin
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1867417886295638018
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/FH%20Admin/FH%20Admin%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://blog.csdn.net/kelenwait/article/details/118199041
