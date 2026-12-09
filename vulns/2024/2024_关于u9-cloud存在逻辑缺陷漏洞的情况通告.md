---
title: 关于U9 cloud存在逻辑缺陷漏洞的情况通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友U9
published: '2024-08-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f481Hi0mE_CVhMaXHUuIWpw3TnO82phT50BTT7Mt_LNYweUXsm3egSti9pugrRxlAPcCfxZcidqz79TSBzs6EtYvgyA8yniA57uFMYdxC54
references: []
---

# 关于U9 cloud存在逻辑缺陷漏洞的情况通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f481Hi0mE_CVhMaXHUuIWpw3TnO82phT50BTT7Mt_LNYweUXsm3egSti9pugrRxlAPcCfxZcidqz79TSBzs6EtYvgyA8yniA57uFMYdxC54) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友U9
- **收录日期**：2024-08-03
- **PoC 状态**：Not yet public

## 描述

攻击者可通过refreshtoken接口获取token，影响U9CE、U9CS和U9V6.6E所有只通过校验token的api接口，可造成数据泄露业务被破坏等问题

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
