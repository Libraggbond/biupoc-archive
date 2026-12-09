---
title: NetMizer 日志管理系统 /data/search/position.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: NetMizer
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UDNUgUG6AXiMUiEW-lbUFuOYV-sSYmuUCXxD-otH6YjAzXYniQ51opbhY-pbj4cHc8kw9htrYflT_xmlWjqvmCtaKZMztXX22uhy3hrv1T3hzAo4ZS5bMkK3AJCBpEF3_wI3
references:
- https://gobysec.net/updates#NetMizer
---

# NetMizer 日志管理系统 /data/search/position.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UDNUgUG6AXiMUiEW-lbUFuOYV-sSYmuUCXxD-otH6YjAzXYniQ51opbhY-pbj4cHc8kw9htrYflT_xmlWjqvmCtaKZMztXX22uhy3hrv1T3hzAo4ZS5bMkK3AJCBpEF3_wI3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：NetMizer
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

NetMizer日志管理系统是一个与NetMizer流量管理设备配合使用的外挂系统，NetMizer是提供集成应用交付和应用安全解决方案以实现业务智能网络的全球供应商。它为全球企业和运营商提供确保关键业务应用的全面可用性、高性能和完善的安全性的解决方案。NetMizer 日志管理系统position.php接口处存在命令执行漏洞，未经身份验证的攻击者可通过该漏洞在服务器端任意执行命令，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#NetMizer
