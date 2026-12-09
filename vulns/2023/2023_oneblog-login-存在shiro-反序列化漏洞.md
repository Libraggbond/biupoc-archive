---
title: OneBlog login 存在Shiro 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: apache
product: OneBlog
published: '2023-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V0PGubbQzUUZdNcn7QhhgeI4J5mzQKwTLWQUbB7ANbkBI1NFRzZ_Uhpbk0BgHGnz5mgDy_MzcA4s4O5XTY6G_sYsdOg
references:
- https://www.ddpoc.com/DVB-2023-5784.html
---

# OneBlog login 存在Shiro 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V0PGubbQzUUZdNcn7QhhgeI4J5mzQKwTLWQUbB7ANbkBI1NFRzZ_Uhpbk0BgHGnz5mgDy_MzcA4s4O5XTY6G_sYsdOg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：OneBlog
- **收录日期**：2023-12-20
- **PoC 状态**：Not yet public

## 描述

OneBlog v2.2.2 及之前的版本存在 shiro 反序列化漏洞，该漏洞源于软件存在硬编码的shiro-key，攻击者可利用该 key生成恶意的序列化数据，在服务器上执行任意代码，执行系统命令、或打入内存马等，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5784.html
