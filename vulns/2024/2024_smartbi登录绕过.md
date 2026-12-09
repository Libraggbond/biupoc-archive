---
title: Smartbi登录绕过
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: smartbi
product: Smartbi
published: '2024-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0rVav_c7W5hrUwbmb4TH4RQDUSaBpW-nWN1wzrYKwmrRPOrWeZVupFXHUGg
references:
- https://www.ddpoc.com/DVB-2024-6698.html
---

# Smartbi登录绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0rVav_c7W5hrUwbmb4TH4RQDUSaBpW-nWN1wzrYKwmrRPOrWeZVupFXHUGg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Smartbi
- **收录日期**：2024-04-10
- **PoC 状态**：Not yet public

## 描述

Smartbi在安装时会内置几个用户，在使用特定接口时，可绕过用户身份认证机制获取其身份凭证，随后可使用获取的身份凭证调用后台接口，可能导致敏感信息泄露和代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6698.html
