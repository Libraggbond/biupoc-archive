---
title: Openfire /spark-form.jsp 路径存在跨站脚本漏洞
cve: ''
severity: 低危
type: XSS
vendor: igniterealtime
product: Openfire
published: '2020-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ODNxOTTek9mjT9Vi2nYt9zB3l6Ug2JnpyRjTrIULSC8v4FByU97ri0JpXIYZ9meTwZdLr7_8PTZpEJSlDNjlyFDj_S5FLYrssPXPomHdhxZeKQ
references:
- https://www.exploit-db.com/exploits/35169
- https://discourse.igniterealtime.org/t/openfire-4-6-0-has-reflective-xss-vulnerabilities/89296
- https://scanrepeat.com/vulnerability-database/openfire-cross-site-scripting
- https://www.coresecurity.com/core-labs/advisories/openfire-multiple-vulnerabilities
- https://sysdream.com/several-vulnerabilities-discovered-in/
- https://www.securin.io/zero-days/cve-2020-24601-ignite-realtime-openfire
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:XSS:OPENFIRE-SEARCH.html
- https://www.tenable.com/plugins/nessus/51143
- http://zone.ci/vulns/ys/335246.html
- https://cve.circl.lu/vuln/cve-2020-35200
- https://nvd.nist.gov/vuln/detail/CVE-2020-35200
- https://www.acunetix.com/vulnerabilities/sca/cve-2020-35200-vulnerability-in-maven-package-org-igniterealtime-openfire-plugins-clientcontrol/
---

# Openfire /spark-form.jsp 路径存在跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ODNxOTTek9mjT9Vi2nYt9zB3l6Ug2JnpyRjTrIULSC8v4FByU97ri0JpXIYZ9meTwZdLr7_8PTZpEJSlDNjlyFDj_S5FLYrssPXPomHdhxZeKQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Openfire
- **收录日期**：2020-12-13
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire是Ignite Realtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire 4.6.0 存在跨站脚本漏洞，该漏洞源于 plugins/clientcontrol/spark-form.jsp Reflective XSS。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/35169
- https://discourse.igniterealtime.org/t/openfire-4-6-0-has-reflective-xss-vulnerabilities/89296
- https://scanrepeat.com/vulnerability-database/openfire-cross-site-scripting
- https://www.coresecurity.com/core-labs/advisories/openfire-multiple-vulnerabilities
- https://sysdream.com/several-vulnerabilities-discovered-in/
- https://www.securin.io/zero-days/cve-2020-24601-ignite-realtime-openfire
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:XSS:OPENFIRE-SEARCH.html
- https://www.tenable.com/plugins/nessus/51143
- http://zone.ci/vulns/ys/335246.html
- https://cve.circl.lu/vuln/cve-2020-35200
- https://nvd.nist.gov/vuln/detail/CVE-2020-35200
- https://www.acunetix.com/vulnerabilities/sca/cve-2020-35200-vulnerability-in-maven-package-org-igniterealtime-openfire-plugins-clientcontrol/
