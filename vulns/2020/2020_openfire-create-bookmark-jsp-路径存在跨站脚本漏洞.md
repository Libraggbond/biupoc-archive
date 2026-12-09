---
title: Openfire /create-bookmark.jsp 路径存在跨站脚本漏洞
cve: ''
severity: 低危
type: XSS
vendor: igniterealtime
product: Openfire
published: '2020-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WQ-VBpAwZ9ONShXijeBN9QaKfJOysaSwtJfpqnG8nK2F46cT907ELWn2jFe36JzcHQcpj1WvepZZ_AVUwtg-UTPZXUcz9eLGROntbbTobnm5gjBSfSc2
references:
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:XSS:OPENFIRE-SEARCH.html
- https://avd.aliyun.com/detail?id=AVD-2020-35201
- https://www.exploit-db.com/exploits/49234
- https://www.securin.io/zero-days/cve-2020-24601-ignite-realtime-openfire
- https://avd.aliyun.com/detail?id=AVD-2020-35127
- https://github.com/igniterealtime/Openfire
- https://discourse.igniterealtime.org/t/openfire-4-6-0-has-stored-xss-vulnerabilities/89276
- https://github.com/advisories/GHSA-q5x3-rg2c-6436
- https://nvd.nist.gov/vuln/detail/CVE-2020-35127
- https://scanrepeat.com/vulnerability-database/openfire-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2020-35199
- https://www.exploit-db.com/exploits/40065
- https://sysdream.com/several-vulnerabilities-discovered-in/
---

# Openfire /create-bookmark.jsp 路径存在跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WQ-VBpAwZ9ONShXijeBN9QaKfJOysaSwtJfpqnG8nK2F46cT907ELWn2jFe36JzcHQcpj1WvepZZ_AVUwtg-UTPZXUcz9eLGROntbbTobnm5gjBSfSc2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Openfire
- **收录日期**：2020-12-13
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire是Ignite Realtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire 4.6.0 存在跨站脚本漏洞，该漏洞源于create-bookmark.jsp groupchatJID存储XSS。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:XSS:OPENFIRE-SEARCH.html
- https://avd.aliyun.com/detail?id=AVD-2020-35201
- https://www.exploit-db.com/exploits/49234
- https://www.securin.io/zero-days/cve-2020-24601-ignite-realtime-openfire
- https://avd.aliyun.com/detail?id=AVD-2020-35127
- https://github.com/igniterealtime/Openfire
- https://discourse.igniterealtime.org/t/openfire-4-6-0-has-stored-xss-vulnerabilities/89276
- https://github.com/advisories/GHSA-q5x3-rg2c-6436
- https://nvd.nist.gov/vuln/detail/CVE-2020-35127
- https://scanrepeat.com/vulnerability-database/openfire-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2020-35199
- https://www.exploit-db.com/exploits/40065
- https://sysdream.com/several-vulnerabilities-discovered-in/
