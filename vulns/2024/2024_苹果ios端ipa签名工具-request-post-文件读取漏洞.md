---
title: 苹果IOS端IPA签名工具 /request_post 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: apple
product: 苹果IOS
published: '2024-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f-E4yUCKMmvRhkrwBjD04l6X3hZhJBCsZWwl2j8ARpoFjtDNR3rRyUvm4Plrr7wMT0fHnqkW4ieHzvHxA6eitzqRNbV5on2Yt9iIRCkqRiLBbZn-8ShU
references: []
---

# 苹果IOS端IPA签名工具 /request_post 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f-E4yUCKMmvRhkrwBjD04l6X3hZhJBCsZWwl2j8ARpoFjtDNR3rRyUvm4Plrr7wMT0fHnqkW4ieHzvHxA6eitzqRNbV5on2Yt9iIRCkqRiLBbZn-8ShU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：苹果IOS
- **收录日期**：2024-10-12
- **PoC 状态**：Not yet public

## 描述

苹果IOS端的IPA签名工具，一键签名APP分身多开，可签名安装未上架AppStore内测应用。苹果IOS端IPA签名工具 request_post 存在任意文件读取漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
