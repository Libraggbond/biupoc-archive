---
title: 致远 M1 移动端 userTokenService 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: 致远M1 移动端
published: '2023-07-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9IwUJhYKSR3JfBlsLZfYs6OO0QraYfd2IZImviy9UqgnuGvvM3pr9oOFTxyNLfXP24zkFgH2EWwdHRHiM8593L-2gn3fg8i58YIURJMMNFzYRQ
references:
- https://gobysec.net/updates#seeyon
---

# 致远 M1 移动端 userTokenService 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9IwUJhYKSR3JfBlsLZfYs6OO0QraYfd2IZImviy9UqgnuGvvM3pr9oOFTxyNLfXP24zkFgH2EWwdHRHiM8593L-2gn3fg8i58YIURJMMNFzYRQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：致远M1 移动端
- **收录日期**：2023-07-13
- **PoC 状态**：Not yet public

## 描述

致远 M1 Server是一个移动服务。致远 M1 Server userTokenService 代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#seeyon
