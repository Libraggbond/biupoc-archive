---
title: 汉明无线管理控制器 main.asp 鉴权绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: 汉明无线管理控制器
published: '2024-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/40Ax80EFPFTd2WwN16q4foDhz09DxU00ERfEkz_5WX_6xdgpTpR52wE_lkYRSj40iRAwCVVPAiIjPWqcaz-TLgBfCGCzHs3UxK9wiG5Mlz2xZA
references:
- https://stack.chaitin.com/vuldb/detail/d790515b-2f7e-4106-b4c3-35670dd05766
---

# 汉明无线管理控制器 main.asp 鉴权绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/40Ax80EFPFTd2WwN16q4foDhz09DxU00ERfEkz_5WX_6xdgpTpR52wE_lkYRSj40iRAwCVVPAiIjPWqcaz-TLgBfCGCzHs3UxK9wiG5Mlz2xZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：汉明无线管理控制器
- **收录日期**：2024-10-28
- **PoC 状态**：Not yet public

## 描述

鉴权绕过漏洞是指攻击者通过某些手段绕过系统的正常权限验证机制，获取未授权的访问或执行权限。这种漏洞通常存在于身份验证、授权检查、权限控制等环节的不足或缺陷中，使得未经授权的用户能够访问或操作敏感数据、执行关键操作，甚至获取系统控制权。汉明无线管理控制器 main.asp 存在鉴权绕过漏洞，请求头带上Cookie: sessionid=admin 即可绕过鉴权访问系统功能

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/d790515b-2f7e-4106-b4c3-35670dd05766
