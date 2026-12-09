---
title: Fortinet FortiGate 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: fortinet
product: Fortinet FortiGate
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zQ8uGeHQELJUSky0qi5VOJCEgoU_oGpjfs9Se4Pb3nj0Hg72OK3WuoL90Bcxz9GJUXrXAvjORD6dxXjI
references:
- https://avd.aliyun.com/detail?id=AVD-2019-16151
- https://cve.imfht.com/detail/CVE-2017-7739
- https://www.sxxdckj.com/cms/a/Fortinet-FortiOS-kua-zhan-jue-ben-lou-dong-CNVD-2023-02487.html
- http://zone.ci/vulns/ys/330838.html
- https://github.com/hktalent/MyDocs/blob/main/Fortigate-SSL-VPN%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E.md
- https://cve.circl.lu/vuln/cnvd-2019-16229
- https://www.secrss.com/articles/13001
- https://db.gcve.eu/vuln/cnvd-2022-50950
- https://sec-consult.com/vulnerability-lab/advisory/fortigate-ssl-vpn-portal-xss-vulnerability/
- https://fortiguard.fortinet.com/psirt/FG-IR-25-736
- https://www.fortiguard.com/psirt/FG-IR-22-224
- https://www.fortiguard.com/psirt/FG-IR-23-485
- https://beaglesecurity.com/blog/vulnerability/fortinet-fortios-cross-site-scripting.html
- https://www.sentinelone.com/vulnerability-database/cve-2022-23438/
---

# Fortinet FortiGate 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zQ8uGeHQELJUSky0qi5VOJCEgoU_oGpjfs9Se4Pb3nj0Hg72OK3WuoL90Bcxz9GJUXrXAvjORD6dxXjI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Fortinet FortiGate
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiGate是美国飞塔（Fortinet）公司的一套网络安全平台。该平台提供防火墙、防病毒和入侵防御（IPS）、应用控制、反垃圾邮件、无线控制器和广域网加速等功能。 Fortinet FortiGate 6.2.1及之前版本和6.0.6及之前版本中存在跨站脚本漏洞。该漏洞源于WEB应用缺少对客户端数据的正确验证。攻击者可利用该漏洞执行客户端代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2019-16151
- https://cve.imfht.com/detail/CVE-2017-7739
- https://www.sxxdckj.com/cms/a/Fortinet-FortiOS-kua-zhan-jue-ben-lou-dong-CNVD-2023-02487.html
- http://zone.ci/vulns/ys/330838.html
- https://github.com/hktalent/MyDocs/blob/main/Fortigate-SSL-VPN%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E.md
- https://cve.circl.lu/vuln/cnvd-2019-16229
- https://www.secrss.com/articles/13001
- https://db.gcve.eu/vuln/cnvd-2022-50950
- https://sec-consult.com/vulnerability-lab/advisory/fortigate-ssl-vpn-portal-xss-vulnerability/
- https://fortiguard.fortinet.com/psirt/FG-IR-25-736
- https://www.fortiguard.com/psirt/FG-IR-22-224
- https://www.fortiguard.com/psirt/FG-IR-23-485
- https://beaglesecurity.com/blog/vulnerability/fortinet-fortios-cross-site-scripting.html
- https://www.sentinelone.com/vulnerability-database/cve-2022-23438/
