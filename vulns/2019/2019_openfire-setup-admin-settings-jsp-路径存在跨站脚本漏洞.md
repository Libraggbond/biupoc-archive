---
title: Openfire /setup-admin-settings.jsp 路径存在跨站脚本漏洞
cve: ''
severity: 低危
type: XSS
vendor: igniterealtime
product: Openfire
published: '2019-08-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TxfURaieFSO2HRpkQnfJvibWieygkTYDfWNVQisy5m7Ofy3XS4uh751RlnssHoJYUq6WxLrLI66bQ4Ertks5ykUAa2wDYJ_asGx5-7L_OKRpX9QxkHp6BVJCL2g
references:
- https://discourse.igniterealtime.org/t/issues-w-setup-admin-settings-jsp/52661
- https://www.miggo.io/vulnerability-database/cve/CVE-2017-15911
- https://www.tenable.com/plugins/nessus/51143
- https://sysdream.com/several-vulnerabilities-discovered-in/
- https://www.exploit-db.com/exploits/40065
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:XSS:OPENFIRE-SEARCH.html
- https://security.snyk.io/vuln/SNYK-JAVA-ORGIGNITEREALTIMEOPENFIRE-3147623
- https://exchange.xforce.ibmcloud.com/vulnerabilities/47835
- https://www.miggo.io/vulnerability-database/cve/CVE-2023-32315
- https://www.securin.io/securin-zero-days/cve-2020-24604-ignite-realtime-openfire
- https://github.com/igniterealtime/Openfire/security/advisories/GHSA-gw42-f939-fhvm
- https://swarm.ptsecurity.com/openfire-admin-console/
- https://ethicalhacking.uk/cve-2023-32315-understanding-the-openfire-admin-console-path-traversal/
- https://vulncheck.com/blog/openfire-cve-2023-32315
- https://scanrepeat.com/vulnerability-database/openfire-cross-site-scripting
- https://vulmon.com/searchpage?q=openfire&page=2
- https://app.opencve.io/cve/?vendor=igniterealtime
- https://www.securin.io/zero-days/cve-2020-24601-ignite-realtime-openfire
- https://nvd.nist.gov/vuln/detail/CVE-2024-25420
---

# Openfire /setup-admin-settings.jsp 路径存在跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TxfURaieFSO2HRpkQnfJvibWieygkTYDfWNVQisy5m7Ofy3XS4uh751RlnssHoJYUq6WxLrLI66bQ4Ertks5ykUAa2wDYJ_asGx5-7L_OKRpX9QxkHp6BVJCL2g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Openfire
- **收录日期**：2019-08-23
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire是Ignite Realtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire 4.4.1之前版本中存在跨站脚本漏洞。该漏洞源于WEB应用缺少对客户端数据的正确验证。攻击者可利用该漏洞执行客户端代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://discourse.igniterealtime.org/t/issues-w-setup-admin-settings-jsp/52661
- https://www.miggo.io/vulnerability-database/cve/CVE-2017-15911
- https://www.tenable.com/plugins/nessus/51143
- https://sysdream.com/several-vulnerabilities-discovered-in/
- https://www.exploit-db.com/exploits/40065
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:XSS:OPENFIRE-SEARCH.html
- https://security.snyk.io/vuln/SNYK-JAVA-ORGIGNITEREALTIMEOPENFIRE-3147623
- https://exchange.xforce.ibmcloud.com/vulnerabilities/47835
- https://www.miggo.io/vulnerability-database/cve/CVE-2023-32315
- https://www.securin.io/securin-zero-days/cve-2020-24604-ignite-realtime-openfire
- https://github.com/igniterealtime/Openfire/security/advisories/GHSA-gw42-f939-fhvm
- https://swarm.ptsecurity.com/openfire-admin-console/
- https://ethicalhacking.uk/cve-2023-32315-understanding-the-openfire-admin-console-path-traversal/
- https://vulncheck.com/blog/openfire-cve-2023-32315
- https://scanrepeat.com/vulnerability-database/openfire-cross-site-scripting
- https://vulmon.com/searchpage?q=openfire&page=2
- https://app.opencve.io/cve/?vendor=igniterealtime
- https://www.securin.io/zero-days/cve-2020-24601-ignite-realtime-openfire
- https://nvd.nist.gov/vuln/detail/CVE-2024-25420
