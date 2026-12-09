---
title: 章管家 /api/personSeal_jdy/saveUser.htm 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问,AI,HW-2025
vendor: ''
product: 章管家
published: '2025-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/it2XDyr46w2KiRBhSSvkmD34bM0_zMVyCCCXK0KfPgLcdl3QHmveWSz3lxURf11qobs50rG5NfQVzv6mXATqLxCMmyRyoZqtCzvUwF0G5l5eA6W2RQ8kTrMYVQ
references:
- http://download.csdn.net/blog/column/10118303/140909718
- https://github.com/Nriver/wy876-POC/blob/main/%E7%AB%A0%E7%AE%A1%E5%AE%B6-%E5%8D%B0%E7%AB%A0%E6%99%BA%E6%85%A7%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E7%AB%A0%E7%AE%A1%E5%AE%B6%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2024-19042).md
- https://cn-sec.com/archives/3624538.html
- https://nosec.org/m/share/5890.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://www.ddpoc.com/DVB-2024-7764.html
---

# 章管家 /api/personSeal_jdy/saveUser.htm 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/it2XDyr46w2KiRBhSSvkmD34bM0_zMVyCCCXK0KfPgLcdl3QHmveWSz3lxURf11qobs50rG5NfQVzv6mXATqLxCMmyRyoZqtCzvUwF0G5l5eA6W2RQ8kTrMYVQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问,AI,HW-2025
- **影响产品**：章管家
- **收录日期**：2025-07-07
- **PoC 状态**：Not yet public

## 描述

章管家是一款用于管理公章使用的系统。该漏洞存在于 /api/personSeal_jdy/saveUser.htm 接口，攻击者可以通过发送特制的请求数据，绕过权限验证，任意添加用户信息，可能导致系统被恶意利用，造成敏感数据泄露和权限滥用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://download.csdn.net/blog/column/10118303/140909718
- https://github.com/Nriver/wy876-POC/blob/main/%E7%AB%A0%E7%AE%A1%E5%AE%B6-%E5%8D%B0%E7%AB%A0%E6%99%BA%E6%85%A7%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E7%AB%A0%E7%AE%A1%E5%AE%B6%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2024-19042).md
- https://cn-sec.com/archives/3624538.html
- https://nosec.org/m/share/5890.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://www.ddpoc.com/DVB-2024-7764.html
