---
title: OwnCloud Desktop Client 安全绕过漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: OwnCloud Desktop Client
published: '2015-10-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4yn3kSAjLyGXalJi7Zo8beVadOJbjJ6AAAis51eaWWrWNkjr_tK3GSHH-EFc6Lr1KGZwmxL4Q1uFKuHDfWiQIaq44g
references: []
---

# OwnCloud Desktop Client 安全绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4yn3kSAjLyGXalJi7Zo8beVadOJbjJ6AAAis51eaWWrWNkjr_tK3GSHH-EFc6Lr1KGZwmxL4Q1uFKuHDfWiQIaq44g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：OwnCloud Desktop Client
- **收录日期**：2015-10-26
- **PoC 状态**：Not yet public

## 描述

ownCloud是德国OwnCloud公司的一套免费且开源的个人云存储解决方案，它提供文件管理、音乐存储、日历等功能。ownCloud Desktop Client是一个用于连接ownCloud服务器的桌面客户端。 OwnCloud Desktop Client 1.8.2之前版本中存在安全漏洞，该漏洞源于程序调用不正确的‘QNetworkReply::ignoreSslErrors’函数时会忽略列表中的的错误。攻击者可借助self-signed证书和与服务器的连接，利用该漏洞绕过用户设置的‘证书不可信’的操作，获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
