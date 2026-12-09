---
title: Novell Access Management 3 SSLVPN 服务 policy.txt修改 绕过VPN限制漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Novell Access Management 3
published: '2007-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B-aMYZj8YVu_2UXlV944NXxKiYcBIhmpB9BvyYwxJPAReu88MoMuUzgwUn0pV6lfr9EzJnWL14yEX6yflpgpPy3dnUS2R9v3EXYE2aeP-oOElm0NNlFfeT2zsSazLWcmNruLoav7jr09uA
references:
- https://stack.chaitin.com/vuldb/detail/066b2ca8-6d4a-4e0a-80cc-6140e5711e37
---

# Novell Access Management 3 SSLVPN 服务 policy.txt修改 绕过VPN限制漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B-aMYZj8YVu_2UXlV944NXxKiYcBIhmpB9BvyYwxJPAReu88MoMuUzgwUn0pV6lfr9EzJnWL14yEX6yflpgpPy3dnUS2R9v3EXYE2aeP-oOElm0NNlFfeT2zsSazLWcmNruLoav7jr09uA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Novell Access Management 3
- **收录日期**：2007-03-07
- **PoC 状态**：Not yet public

## 描述

Novell Access Management 3 SSLVPN 服务允许远程认证用户通过先使policy.txt只读，再断开连接，然后手动修改policy.txt，来绕过VPN限制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/066b2ca8-6d4a-4e0a-80cc-6140e5711e37
