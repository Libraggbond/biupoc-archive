---
title: 奇安信SSLVPN 任意用户登陆漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: 奇安信
product: ssl
published: '2023-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_47jL6J8orqptihLD5R7Sa2tbQx985PqCOgtDQ98Ltw731cAiVjkD-hHT6hbiCB8gMYqs6pjQ4KCzI2anRkXyPNF4A
references:
- https://stack.chaitin.com/vuldb/detail/64589df2-07b0-46bb-abac-1023c795407d
---

# 奇安信SSLVPN 任意用户登陆漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_47jL6J8orqptihLD5R7Sa2tbQx985PqCOgtDQ98Ltw731cAiVjkD-hHT6hbiCB8gMYqs6pjQ4KCzI2anRkXyPNF4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：ssl
- **收录日期**：2023-06-06
- **PoC 状态**：Not yet public

## 描述

奇安信VPN 存在权限绕过漏洞，攻击者可以构造特殊的请求包，调用后台接口遍历用户名以及修改任意用户密码

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/64589df2-07b0-46bb-abac-1023c795407d
