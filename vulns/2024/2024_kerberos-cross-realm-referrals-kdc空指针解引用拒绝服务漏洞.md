---
title: Kerberos Cross-Realm Referrals KDC空指针解引用拒绝服务漏洞
cve: ''
severity: ''
type: Dos
vendor: ''
product: Kerberos
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a0emNl8MqvSz3_91-Srw5aZIoymXJvlcOqZ_JTNCJGX9IzQr0jruEtpRYLFuF9GoOOF32m-Zi3WHi6xfX8eoxwHzB5x5dfT8Y4Taa6LdAB-G1L6WAZK8vshb20j057uihQ
references: []
---

# Kerberos Cross-Realm Referrals KDC空指针解引用拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a0emNl8MqvSz3_91-Srw5aZIoymXJvlcOqZ_JTNCJGX9IzQr0jruEtpRYLFuF9GoOOF32m-Zi3WHi6xfX8eoxwHzB5x5dfT8Y4Taa6LdAB-G1L6WAZK8vshb20j057uihQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **漏洞类型**：Dos
- **影响产品**：Kerberos
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

Kerberos中存在拒绝服务漏洞，该漏洞是由process_tgs_req()函数中的一个空指针解引用引起。函数中某些特殊的失败条件会导致helper函数返回成功值。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
