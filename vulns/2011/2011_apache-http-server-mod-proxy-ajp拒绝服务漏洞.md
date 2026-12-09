---
title: Apache HTTP Server mod_proxy_ajp拒绝服务漏洞
cve: ''
severity: 中危
type: 拒绝服务
vendor: apache
product: HTTP
published: '2011-09-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Kj88NO4Aob5XOgDBASrWUYKNi-dZi4xpVdedfeK27DBmS_WbislAIcOlgwkVFRTK8fMlABQjwMEsM75Rzq8fEfUAnYfFzJeVo11t
references: []
---

# Apache HTTP Server mod_proxy_ajp拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Kj88NO4Aob5XOgDBASrWUYKNi-dZi4xpVdedfeK27DBmS_WbislAIcOlgwkVFRTK8fMlABQjwMEsM75Rzq8fEfUAnYfFzJeVo11t) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：拒绝服务
- **影响产品**：HTTP
- **收录日期**：2011-09-20
- **PoC 状态**：Not yet public

## 描述

Apache HTTP Server是美国阿帕奇（Apache）软件基金会的一款开源网页服务器。该服务器具有快速、可靠且可通过简单的API进行扩充的特点。 Apache HTTP Server的mod_proxy_balancer中存在拒绝服务漏洞。此漏洞源于在与mod_proxy_balancer结合使用时，mod_proxy_ajp对畸形HTTP请求处理时的错误。远程攻击者可通过发送特制的HTTP请求，造成后端服务器故障，直到重试超时结束后才会结束临时DoS。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
