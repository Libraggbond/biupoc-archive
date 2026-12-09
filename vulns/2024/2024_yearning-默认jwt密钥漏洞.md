---
title: yearning 默认jwt密钥漏洞
cve: ''
severity: 高危
type: 密码学问题
vendor: yearning
product: yearning
published: '2024-08-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1V4BMpU4Zeku24QlcFgQVW9MvNpxk2Sr_XRtoW8erivX9mIyl78APn3qP2W6n3XFm9yUUEgMeb2W
references:
- https://stack.chaitin.com/vuldb/detail/d59f8504-5eb3-4b33-861d-02d8bfa957c7
---

# yearning 默认jwt密钥漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1V4BMpU4Zeku24QlcFgQVW9MvNpxk2Sr_XRtoW8erivX9mIyl78APn3qP2W6n3XFm9yUUEgMeb2W) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：密码学问题
- **影响产品**：yearning
- **收录日期**：2024-08-26
- **PoC 状态**：Not yet public

## 描述

yearning 存在默认jwt密钥漏洞，攻击者可以伪造 jwt token获取管理员权限导致敏感信息泄露或被篡改

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/d59f8504-5eb3-4b33-861d-02d8bfa957c7
