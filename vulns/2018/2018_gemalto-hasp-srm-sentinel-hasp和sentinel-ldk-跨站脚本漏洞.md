---
title: Gemalto HASP SRM、Sentinel HASP和Sentinel LDK 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Gemalto HASP SRM、Sentinel HASP和Sentinel LDK
published: '2018-05-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z8YfBMrOwIN1Gk9GNYTGKHR4fpPLkOZ4QcVPfHmpdT-CH_hjcR0o7QRGiaV2KLlc3HRTdP_G0ZR5DvMIygBpKypq8-Hg5RRFsky8K79XaKHf1w
references: []
---

# Gemalto HASP SRM、Sentinel HASP和Sentinel LDK 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z8YfBMrOwIN1Gk9GNYTGKHR4fpPLkOZ4QcVPfHmpdT-CH_hjcR0o7QRGiaV2KLlc3HRTdP_G0ZR5DvMIygBpKypq8-Hg5RRFsky8K79XaKHf1w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Gemalto HASP SRM、Sentinel HASP和Sentinel LDK
- **收录日期**：2018-05-03
- **PoC 状态**：Not yet public

## 描述

Gemalto HASP SRM、Sentinel HASP和Sentinel LDK都是美国金雅拓（Gemalto）公司的产品。Gemalto HASP SRM和Sentinel HASP都是加密锁驱动程序。Sentinel LDK是一套许可证管理工具。License Manager service是其中的一个许可证管理服务。 Gemalto HASP SRM、Sentinel HASP和Sentinel LDK 2.10版本至7.66版本中的License Manager服务存在跨站脚本漏洞。远程攻击者可利用该漏洞向管理控制中心（ACC）中的日志页面注入恶意的Web脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
