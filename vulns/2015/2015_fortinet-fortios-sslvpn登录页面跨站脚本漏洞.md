---
title: Fortinet FortiOS sslvpn登录页面跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: fortinet
product: Fortinet FortiOS
published: '2015-05-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rHyuKvXZ1YYheeHydnCjKI52qpszaMbggwx09RSTTl3B9G1RnbRfhDsbxtbplAum-5t0lXucMoJ6RhvNmZNPmlIvsNFxNLlVEm4b3H2w
references:
- https://stack.chaitin.com/vuldb/detail/ef022f80-5933-4185-b6aa-d68aefa5c331
---

# Fortinet FortiOS sslvpn登录页面跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rHyuKvXZ1YYheeHydnCjKI52qpszaMbggwx09RSTTl3B9G1RnbRfhDsbxtbplAum-5t0lXucMoJ6RhvNmZNPmlIvsNFxNLlVEm4b3H2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Fortinet FortiOS
- **收录日期**：2015-05-13
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiOS是美国飞塔（Fortinet）公司开发的一套专用于FortiGate网络安全平台上的安全操作系统。该系统为用户提供防火墙、防病毒、IPSec/SSL VPN、Web内容过滤和反垃圾邮件等多种安全功能。 Fortinet FortiOS 5.2.3之前5.2.x版本的sslvpn登录页面存在跨站脚本漏洞。远程攻击者可利用该漏洞注入任意Web脚本或HTML。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/ef022f80-5933-4185-b6aa-d68aefa5c331
