---
title: Fortinet FortiOS/FortiProxy 认证绕过漏洞
cve: ''
severity: 严重
type: 鉴权绕过
vendor: fortinet
product: Fortinet FortiOS FortiProxy
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YwMO_UKF2k1FkuFoJB1tbxUIopVdqy3lyeSl_YQsKtb1SY93eOnuBlzicASAoImBoLlCoD5SHcUHRC8j4EO5eLf-
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-55591
- https://fortiguard.fortinet.com/psirt/FG-IR-24-535
- https://www.secrss.com/articles/74704
- https://nsfocusglobal.com/fortinet-os-fortiproxy-authentication-bypass-vulnerability-cve-2024-55591-notification/
- https://stack.chaitin.com/vuldb/detail/bd910020-4139-4b74-a949-f1d1ec96c9d3
- https://blog.nsfocus.net/cve-2024-55591/
- https://cloud.tencent.com/developer/article/2549739
- https://fortifiedhealthsecurity.com/blog/threat-bulletin/fortios-and-fortiproxy/
- https://www.truesec.com/hub/blog/fortinet-bypass-vulnerability-cve-2024-55591-exploited
- https://www.fortra.com/security/emerging-threats/fortios-fortiproxy-authentication-bypass-nodejs-websocket-module
- https://github.com/watchtowrlabs/fortios-auth-bypass-poc-CVE-2024-55591
---

# Fortinet FortiOS/FortiProxy 认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YwMO_UKF2k1FkuFoJB1tbxUIopVdqy3lyeSl_YQsKtb1SY93eOnuBlzicASAoImBoLlCoD5SHcUHRC8j4EO5eLf-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：鉴权绕过
- **影响产品**：Fortinet FortiOS FortiProxy
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiOS和Fortinet FortiProxy都是美国飞塔（Fortinet）公司的产品。Fortinet FortiOS是一套专用于FortiGate网络安全平台上的安全操作系统。该系统为用户提供防火墙、防病毒、IPSec/SSLVPN、Web内容过滤和反垃圾邮件等多种安全功能。Fortinet FortiProxy是一种安全的网络代理，通过结合多种检测技术，如Web过滤、DNS过滤、DLP、反病毒、入侵防御和高级威胁保护，可以保护员工免受网络攻击。FortiProxy有助于减少带宽需求，并通过内容和视频缓存优化网络。 Fortinet FortiOS和FortiProxy存在安全漏洞，该漏洞源于包含一个身份验证绕过漏洞。远程攻击者利用该漏洞可以通过对Node.js websocket模块的精心设计请求获取超级管理员权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-55591
- https://fortiguard.fortinet.com/psirt/FG-IR-24-535
- https://www.secrss.com/articles/74704
- https://nsfocusglobal.com/fortinet-os-fortiproxy-authentication-bypass-vulnerability-cve-2024-55591-notification/
- https://stack.chaitin.com/vuldb/detail/bd910020-4139-4b74-a949-f1d1ec96c9d3
- https://blog.nsfocus.net/cve-2024-55591/
- https://cloud.tencent.com/developer/article/2549739
- https://fortifiedhealthsecurity.com/blog/threat-bulletin/fortios-and-fortiproxy/
- https://www.truesec.com/hub/blog/fortinet-bypass-vulnerability-cve-2024-55591-exploited
- https://www.fortra.com/security/emerging-threats/fortios-fortiproxy-authentication-bypass-nodejs-websocket-module
- https://github.com/watchtowrlabs/fortios-auth-bypass-poc-CVE-2024-55591
