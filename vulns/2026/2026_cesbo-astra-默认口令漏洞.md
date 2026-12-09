---
title: Cesbo Astra 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: Cesbo Astra
published: '2026-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qUXKBT8mpINzyDwqm4br5R1WSbyA3Jg7X9nF0_OuQCOHGtMSWY-pwwhuLd7LrX-Ao23HBXUdKJKk
references:
- https://gobysec.net/updates#
---

# Cesbo Astra 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qUXKBT8mpINzyDwqm4br5R1WSbyA3Jg7X9nF0_OuQCOHGtMSWY-pwwhuLd7LrX-Ao23HBXUdKJKk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Cesbo Astra
- **收录日期**：2026-08-07
- **PoC 状态**：Not yet public

## 描述

Cesbo Astra 是由 Cesba 公司开发的专业的 IPTV 流媒体服务器平台，提供强大的数字电视信号处理和管理能力。该产品支持多种流媒体协议（DVB-S/S2、DVB-T/T2、DVB-C、ISDB-T 等），可实现对卫星、地面、有线数字电视信号的接收、编码、转码和分发，广泛应用于广电运营商、酒店 IPTV 系统、企业视频分发等场景。Astra Control Panel 是其 Web 管理控制面板，提供流媒体频道管理、输入输出流配置、适配器管理、监控系统状态等功能。Cesbo Astra Control Panel 存在默认口令漏洞，系统在部分部署中预设了默认的管理员凭据 admin/admin，攻击者可直接利用这些凭据通过 Basic Auth 认证登录管理后台，获取流媒体服务器的完全控制权限，查看和修改关键配置信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
