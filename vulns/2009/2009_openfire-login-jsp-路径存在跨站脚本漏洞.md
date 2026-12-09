---
title: Openfire /login.jsp 路径存在跨站脚本漏洞
cve: ''
severity: 低危
type: XSS
vendor: igniterealtime
product: Openfire
published: '2009-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UbrxHAqdvSDXrPiB9Es48VbqumB6L1lqS8R-ubqdMAPwfuEyBAWmXrilysfVhsMkURRkTAd9AWxzKrtwGhevraqA46qffgRZbSX9MsU
references:
- https://www.tenablecloud.cn/plugins/nessus/51143
- https://cve.imfht.com/detail/CVE-2005-4876?lang=en
- https://www.exploit-db.com/exploits/32249
- https://www.nsfocus.net/vulndb/12591
- https://zone.ci/aliyun/ali_nvd/229793.html
- https://www.secrss.com/articles/55627?app=1
- https://www.securin.io/zero-days/cve-2020-24601-ignite-realtime-openfire
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:XSS:OPENFIRE-SEARCH.html
- https://0xf4n9x.github.io/cve-2023-32315-openfire-auth-bypass.html
- https://www.wangsu.com/news/content/blog/3614
- https://discourse.igniterealtime.org/t/openfire-security-vulnerabilities/52478
- https://nvd.nist.gov/vuln/detail/CVE-2008-6510
- https://www.openwall.com/lists/oss-security/2008/08/14/4
- https://www.cve.org/CVERecord?id=CVE-2005-4877
- https://app.opencve.io/cve/?vendor=igniterealtime
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46486
- https://seclists.org/fulldisclosure/2018/Jun/13
- https://security.zone.ci/aliyun/ali_nvd/236736.html
- https://qkl.seebug.org/vuldb/ssvid-99695
- https://www.hackhat.org/Hacker-topic/3452.html/
- https://www.ctfiot.com/135185.html
- https://download.igniterealtime.org/openfire/docs/latest/changelog.html
---

# Openfire /login.jsp 路径存在跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UbrxHAqdvSDXrPiB9Es48VbqumB6L1lqS8R-ubqdMAPwfuEyBAWmXrilysfVhsMkURRkTAd9AWxzKrtwGhevraqA46qffgRZbSX9MsU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Openfire
- **收录日期**：2009-03-24
- **PoC 状态**：Not yet public

## 描述

Openfire（前称Wildfire）是IgniteRealtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Openfire服务器中的多个安全漏洞可能允许攻击者在操作系统上执行任意代码，具体取决于特定的运行时环境。 login.jsp的url参数和username参数存在跨站脚本漏洞，攻击者可以操控这些参数指定认证后用户将被转发到的目的地。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/nessus/51143
- https://cve.imfht.com/detail/CVE-2005-4876?lang=en
- https://www.exploit-db.com/exploits/32249
- https://www.nsfocus.net/vulndb/12591
- https://zone.ci/aliyun/ali_nvd/229793.html
- https://www.secrss.com/articles/55627?app=1
- https://www.securin.io/zero-days/cve-2020-24601-ignite-realtime-openfire
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:XSS:OPENFIRE-SEARCH.html
- https://0xf4n9x.github.io/cve-2023-32315-openfire-auth-bypass.html
- https://www.wangsu.com/news/content/blog/3614
- https://discourse.igniterealtime.org/t/openfire-security-vulnerabilities/52478
- https://nvd.nist.gov/vuln/detail/CVE-2008-6510
- https://www.openwall.com/lists/oss-security/2008/08/14/4
- https://www.cve.org/CVERecord?id=CVE-2005-4877
- https://app.opencve.io/cve/?vendor=igniterealtime
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46486
- https://seclists.org/fulldisclosure/2018/Jun/13
- https://security.zone.ci/aliyun/ali_nvd/236736.html
- https://qkl.seebug.org/vuldb/ssvid-99695
- https://www.hackhat.org/Hacker-topic/3452.html/
- https://www.ctfiot.com/135185.html
- https://download.igniterealtime.org/openfire/docs/latest/changelog.html
