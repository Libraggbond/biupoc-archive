---
title: 致远OA syncConfigManager 方法存在远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 致远
product: 致远OA
published: '2023-08-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aqS28twZAqbPqdb2PyeaYLxkpxOZ-Bf0nX9PPpgif9a_B8U-ABtwbG-fY3E7vIb3gwHc0adJZyUTEopCKuKW6V_X3_yu7IV2H1DtQopkLsRsIiRttF3qnP-x
references:
- https://stack.chaitin.com/vuldb/detail/fd218687-7b6d-4aa5-8e6e-bf9b4a0ad077
---

# 致远OA syncConfigManager 方法存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aqS28twZAqbPqdb2PyeaYLxkpxOZ-Bf0nX9PPpgif9a_B8U-ABtwbG-fY3E7vIb3gwHc0adJZyUTEopCKuKW6V_X3_yu7IV2H1DtQopkLsRsIiRttF3qnP-x) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：致远OA
- **收录日期**：2023-08-10
- **PoC 状态**：Not yet public

## 描述

在致远OA 攻击者可通过构造恶意请求，绕过登陆鉴权后调用 syncConfigManager 方法进行代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/fd218687-7b6d-4aa5-8e6e-bf9b4a0ad077
