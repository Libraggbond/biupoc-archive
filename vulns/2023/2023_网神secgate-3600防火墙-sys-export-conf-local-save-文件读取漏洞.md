---
title: 网神SecGate 3600防火墙 sys_export_conf_local_save 文件读取漏洞
cve: ''
severity: 严重
type: 文件读取
vendor: ''
product: 网神SecGate 3600防火墙
published: '2023-06-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/p29K7-UU9dglhHn853oe8LQUMjjMRn9RaUjJk1VSMn7A0hYlbetCsiGcvrjAuhxanK2wKHDqTfkhChEp3UtMVmpqQjLhinCZQoRoDlyqvpSpXQ9bg-zxr7hSKa7TZPmI-eZMog
references:
- https://gobysec.net/updates#Netgod
---

# 网神SecGate 3600防火墙 sys_export_conf_local_save 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p29K7-UU9dglhHn853oe8LQUMjjMRn9RaUjJk1VSMn7A0hYlbetCsiGcvrjAuhxanK2wKHDqTfkhChEp3UtMVmpqQjLhinCZQoRoDlyqvpSpXQ9bg-zxr7hSKa7TZPmI-eZMog) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取
- **影响产品**：网神SecGate 3600防火墙
- **收录日期**：2023-06-15
- **PoC 状态**：Not yet public

## 描述

网神SecGate 3600防火墙是基于状态检测包过滤和应用级代理的复合型硬件防火墙，是专门面向大中型企业、政府、军队、高校等用户开发的新一代专业防火墙设备，支持外部攻击防范、内网安全、网络访问权限控制、网络流量监控和带宽管理、动态路由、网页内容过滤、邮件内容过滤、IP冲突检测等功能，能够有效地保证网络的安全；产品提供灵活的网络路由/桥接能力，支持策略路由，多出口链路聚合；提供多种智能分析和管理手段，支持邮件告警，支持日志审计，提供全面的网络管理监控，协助网络管理员完成网络的安全管理。网神SecGate 3600防火墙存在文件读取漏洞，攻击者可以通过该漏洞获取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Netgod
