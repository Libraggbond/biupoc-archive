---
title: 无忧网络验证系统 getInfo SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 无忧网络验证系统
published: '2024-04-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MHIW_XDF_Zzic_IpatIAePz9qh8D8qVZy1RNt-D3ao7j8mDF3mix5dpTMCNnJODnFIA-sD6HhAtHs1eovy7xBTqIzm_1ZUD9r5MQ
references:
- https://www.ddpoc.com/DVB-2024-6693.html
---

# 无忧网络验证系统 getInfo SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MHIW_XDF_Zzic_IpatIAePz9qh8D8qVZy1RNt-D3ao7j8mDF3mix5dpTMCNnJODnFIA-sD6HhAtHs1eovy7xBTqIzm_1ZUD9r5MQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：无忧网络验证系统
- **收录日期**：2024-04-09
- **PoC 状态**：Not yet public

## 描述

无忧网络验证系统是一套安全稳定高效的网络验证系统，基于统一核心的通用互联网+信息化服务解决方案，专为软件作者设计。无忧网络验证系统 getInfo接口处存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6693.html
