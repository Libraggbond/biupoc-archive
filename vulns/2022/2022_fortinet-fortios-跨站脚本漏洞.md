---
title: Fortinet FortiOS 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: fortinet
product: Fortinet FortiOS
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zcQB2rKUlCC4l9qipq_rsV1TRYowpqlgqkeJE-IizP1LhvBiJMdnOoFFms1CllqXXptV90OhBGXCVw
references:
- https://avd.aliyun.com/detail?id=AVD-2019-16151
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-14601
- https://cve.imfht.com/detail/CVE-2017-3127
- https://www.sxxdckj.com/cms/a/Fortinet-FortiOS-kua-zhan-jue-ben-lou-dong-CNVD-2023-02487.html
- http://zone.ci/vulns/ys/330838.html
- https://cve.circl.lu/vuln/cnvd-2019-16229
- https://avd.aliyun.com/detail?id=AVD-2024-23111
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-12796
- https://db.gcve.eu/vuln/cnvd-2018-03219
- https://www.tenablecloud.cn/plugins/nessus/163252
- https://cve.imfht.com/detail/CVE-2017-7739
- https://www.tenablecloud.cn/plugins/nessus/129782
- https://beaglesecurity.com/blog/vulnerability/fortinet-fortios-cross-site-scripting.html
- https://www.kb.cert.org/vuls/id/728638
- https://www.fortiguard.com/psirt/FG-IR-22-224
- https://www.tenable.com/plugins/nessus/270363
- https://www.sentinelone.com/vulnerability-database/cve-2022-23438/
- https://sec-consult.com/vulnerability-lab/advisory/fortigate-ssl-vpn-portal-xss-vulnerability/
- https://fortiguard.fortinet.com/psirt/FG-IR-26-117
---

# Fortinet FortiOS 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zcQB2rKUlCC4l9qipq_rsV1TRYowpqlgqkeJE-IizP1LhvBiJMdnOoFFms1CllqXXptV90OhBGXCVw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Fortinet FortiOS
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiOS是美国飞塔（Fortinet）公司的一套专用于FortiGate网络安全平台上的安全操作系统。该系统为用户提供防火墙、防病毒、IPSec/SSLVPN、Web内容过滤和反垃圾邮件等多种安全功能。 Fortinet FortiOS存在跨站脚本漏洞，该漏洞的存在是由于在处理HTTP报头时对用户提供的数据没有进行充分的清理。远程攻击者可利用该漏洞可以发送一个特殊制作的Host头，并在用户的浏览器中执行任意的HTML和脚本代码，从而攻击易受攻击的网站。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2019-16151
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-14601
- https://cve.imfht.com/detail/CVE-2017-3127
- https://www.sxxdckj.com/cms/a/Fortinet-FortiOS-kua-zhan-jue-ben-lou-dong-CNVD-2023-02487.html
- http://zone.ci/vulns/ys/330838.html
- https://cve.circl.lu/vuln/cnvd-2019-16229
- https://avd.aliyun.com/detail?id=AVD-2024-23111
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-12796
- https://db.gcve.eu/vuln/cnvd-2018-03219
- https://www.tenablecloud.cn/plugins/nessus/163252
- https://cve.imfht.com/detail/CVE-2017-7739
- https://www.tenablecloud.cn/plugins/nessus/129782
- https://beaglesecurity.com/blog/vulnerability/fortinet-fortios-cross-site-scripting.html
- https://www.kb.cert.org/vuls/id/728638
- https://www.fortiguard.com/psirt/FG-IR-22-224
- https://www.tenable.com/plugins/nessus/270363
- https://www.sentinelone.com/vulnerability-database/cve-2022-23438/
- https://sec-consult.com/vulnerability-lab/advisory/fortigate-ssl-vpn-portal-xss-vulnerability/
- https://fortiguard.fortinet.com/psirt/FG-IR-26-117
