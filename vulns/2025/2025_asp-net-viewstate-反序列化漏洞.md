---
title: ASP.NET ViewState 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: ASP.NET
published: '2025-04-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TiMvWHmohexwRZWMQtFBEmi2nl_5aqg6gUDTNz-WYbDT4gKrcHwdG8cfGPZgdrt_zkx4aYgtpNVJPqOVaw
references:
- https://blog.csdn.net/qq_33163046/article/details/141549823
- https://www.cnblogs.com/zpchcbd/p/15112047.html
- https://github.com/GXB-BIT/ASP.NET-Deserialization
- https://www.4hou.com/posts/GYq7
- https://devco.re/blog/2020/03/11/play-with-dotnet-viewstate-exploit-and-create-fileless-webshell/
- https://zhuanlan.zhihu.com/p/365126612
- https://www.anquanke.com/post/id/221630
- https://cloud.google.com/blog/topics/threat-intelligence/viewstate-deserialization-zero-day-vulnerability
- https://portswigger.net/kb/issues/00400600_asp-net-viewstate-without-mac-enabled
- https://www.claranet.com/us/blog/2019-06-13-exploiting-viewstate-deserialization-using-blacklist3r-and-ysoserialnet
- https://swapneildash.medium.com/deep-dive-into-net-viewstate-deserialization-and-its-exploitation-54bf5b788817
- https://soroush.me/blog/exploiting-deserialisation-in-asp-net-via-viewstate
- https://github.com/3thernet/viewstate-deserialization-lab
---

# ASP.NET ViewState 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TiMvWHmohexwRZWMQtFBEmi2nl_5aqg6gUDTNz-WYbDT4gKrcHwdG8cfGPZgdrt_zkx4aYgtpNVJPqOVaw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：ASP.NET
- **收录日期**：2025-04-23
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_33163046/article/details/141549823
- https://www.cnblogs.com/zpchcbd/p/15112047.html
- https://github.com/GXB-BIT/ASP.NET-Deserialization
- https://www.4hou.com/posts/GYq7
- https://devco.re/blog/2020/03/11/play-with-dotnet-viewstate-exploit-and-create-fileless-webshell/
- https://zhuanlan.zhihu.com/p/365126612
- https://www.anquanke.com/post/id/221630
- https://cloud.google.com/blog/topics/threat-intelligence/viewstate-deserialization-zero-day-vulnerability
- https://portswigger.net/kb/issues/00400600_asp-net-viewstate-without-mac-enabled
- https://www.claranet.com/us/blog/2019-06-13-exploiting-viewstate-deserialization-using-blacklist3r-and-ysoserialnet
- https://swapneildash.medium.com/deep-dive-into-net-viewstate-deserialization-and-its-exploitation-54bf5b788817
- https://soroush.me/blog/exploiting-deserialisation-in-asp-net-via-viewstate
- https://github.com/3thernet/viewstate-deserialization-lab
