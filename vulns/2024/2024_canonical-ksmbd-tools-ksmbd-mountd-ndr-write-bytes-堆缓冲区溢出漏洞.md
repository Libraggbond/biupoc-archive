---
title: Canonical ksmbd-tools ksmbd.mountd ndr_write_bytes 堆缓冲区溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: ''
product: Canonical ksmbd-tools
published: '2024-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b_oHrLPfxZEAdYZn22zaNM29lme5qlq6QuBkobgpbHe7B-Q5cShFaCZpl6nANALZ0CXfYmXzoYAgMiKkWs_IcyGVH6SnkKaGam0ChRwyfVayB3y5YGR8zrRyAuXACAC7Vw
references: []
---

# Canonical ksmbd-tools ksmbd.mountd ndr_write_bytes 堆缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b_oHrLPfxZEAdYZn22zaNM29lme5qlq6QuBkobgpbHe7B-Q5cShFaCZpl6nANALZ0CXfYmXzoYAgMiKkWs_IcyGVH6SnkKaGam0ChRwyfVayB3y5YGR8zrRyAuXACAC7Vw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：Canonical ksmbd-tools
- **收录日期**：2024-03-21
- **PoC 状态**：Not yet public

## 描述

Canonical ksmbd-tools中存在堆缓冲区溢出漏洞。该漏洞是由于未对提交给ksmbd.mountd后台程序的RPC WKSSVC请求进行充分验证造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
