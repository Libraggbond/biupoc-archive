---
title: MagnusBilling /mbilling/index.php/authentication/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: magnussolution
product: MagnusBilling
published: '2026-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pv8kjKwsAhXCOPmcVn9E0dQkPvUgOfzGSYBNhJROe0trz6ImQPdm2DPAGuLnFVFjPpfB8QqEvzeVLerXjSzKl1Z4Z3Enz-Qa6ldQ0NOEr4Bl4VVyiAFFOlIjXSz70Q
references:
- https://pentest-tools.com/vulnerabilities-exploits/magnusbilling-default-login_27145
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/magnusbilling/magnusbilling-default-login.yaml
- https://chocapikk.com/posts/2025/magnusbilling/
- https://cve.imfht.com/detail/CVE-2013-2547?lang=en
---

# MagnusBilling /mbilling/index.php/authentication/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pv8kjKwsAhXCOPmcVn9E0dQkPvUgOfzGSYBNhJROe0trz6ImQPdm2DPAGuLnFVFjPpfB8QqEvzeVLerXjSzKl1Z4Z3Enz-Qa6ldQ0NOEr4Bl4VVyiAFFOlIjXSz70Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：MagnusBilling
- **收录日期**：2026-04-17
- **PoC 状态**：Not yet public

## 描述

MagnusBilling 是一款开源的 VoIP 计费和运营支持系统（OSS/BSS），专为 ITSP（互联网电话服务提供商）、电信运营商和呼叫中心设计。该产品提供完整的电信业务管理功能，包括费率管理、客户管理、呼叫路由配置、账单生成、支付处理、实时监控和报表分析等核心模块。MagnusBilling 采用 PHP+MySQL 架构开发，支持多种 VoIP 协议（SIP、IAX2），提供 Web 管理界面和 REST API，广泛应用于 VoIP 批发、零售电话卡、回拨服务和呼叫中心等场景。MagnusBilling 的 /mbilling/index.php/authentication/login 接口存在默认口令漏洞，系统使用了预设的默认管理员凭证（用户名 root，密码 magnus），攻击者可直接使用这些凭据登录系统，获取管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/magnusbilling-default-login_27145
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/magnusbilling/magnusbilling-default-login.yaml
- https://chocapikk.com/posts/2025/magnusbilling/
- https://cve.imfht.com/detail/CVE-2013-2547?lang=en
