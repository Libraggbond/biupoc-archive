---
title: 苹果IOS端的IPA签名工具 存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取,SSRF
vendor: apple
product: 苹果IOS IPA签名工具
published: '2024-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W_TezQwEqVk8AaBqX1H_y5vCXg6BL3kVKiUs1w5FjoJ4ALPe5ACexk2guqRcdv5ZZH2PHiWma2pz0REJ9Xlde5ub2TSHoiN1v7bw8LLdjGvYMpGZI-NM9A
references: []
---

# 苹果IOS端的IPA签名工具 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W_TezQwEqVk8AaBqX1H_y5vCXg6BL3kVKiUs1w5FjoJ4ALPe5ACexk2guqRcdv5ZZH2PHiWma2pz0REJ9Xlde5ub2TSHoiN1v7bw8LLdjGvYMpGZI-NM9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取,SSRF
- **影响产品**：苹果IOS IPA签名工具
- **收录日期**：2024-09-23
- **PoC 状态**：Not yet public

## 描述

苹果IOS端的IPA签名工具是对应用进行签名，以便在设备上安装和运行的工具，其存在任意文件读取漏洞，攻击者可读取系统内部敏感配置文件信息，导致信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
