---
title: Canonical ksmbd-tools ksmbd.mountd smb_read_sid 堆缓冲区溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: ''
product: Canonical ksmbd-tools
published: '2024-03-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8CTnitAeHAWpOxy08eqqzQx7L-cUnBp9w1Faqmh3rI7KUmNtWJSWPfA0u0oL1tdKOloq8NMjMyZb5kaD9YDNtdV0eXpTvruuRggRzIRl_g3BO9sQddaxtVxDXXpG
references: []
---

# Canonical ksmbd-tools ksmbd.mountd smb_read_sid 堆缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8CTnitAeHAWpOxy08eqqzQx7L-cUnBp9w1Faqmh3rI7KUmNtWJSWPfA0u0oL1tdKOloq8NMjMyZb5kaD9YDNtdV0eXpTvruuRggRzIRl_g3BO9sQddaxtVxDXXpG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：Canonical ksmbd-tools
- **收录日期**：2024-03-29
- **PoC 状态**：Not yet public

## 描述

Canonical ksmbd-tools中存在堆缓冲区溢出漏洞。此漏洞是由于未对提交给ksmbd.mountd后台程序的LSARPC请求进行充分验证造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
