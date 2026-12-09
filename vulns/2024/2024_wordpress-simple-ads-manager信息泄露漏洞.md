---
title: WordPress Simple Ads Manager信息泄露漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: wordpress
product: WordPress
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5r1Y2l1PDwywp7q2t3VBglx2LJ7CYXNdErFSMnadKCo4X7PgpXO2Sx2_gBMeTHEF8C7bqyO_8zICzZtJGOmYcw1SigyrmoILoA
references:
- https://www.fortiguard.com/encyclopedia/ips/40592
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/simple-ads-manager
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-simple-ads-manager-multiple-vulnerabilities-2-6-96/
- https://www.exploit-db.com/exploits/36615
- https://nvd.nist.gov/vuln/detail/CVE-2015-2826
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:PHP:WP-SIMPLE-ADS-MGR-MUL.html
- https://seclists.org/oss-sec/2015/q3/13
- https://advisories.checkpoint.com/defense/advisories/public/2015/cpai-2015-1225.html/
---

# WordPress Simple Ads Manager信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5r1Y2l1PDwywp7q2t3VBglx2LJ7CYXNdErFSMnadKCo4X7PgpXO2Sx2_gBMeTHEF8C7bqyO_8zICzZtJGOmYcw1SigyrmoILoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：WordPress
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

WordPress Simple Ads Manager中的sam-ajax-admin.php存在信息泄露漏洞。此漏洞是由于软件没有正确的处理sam-ajax-admin.php页面的参数导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.fortiguard.com/encyclopedia/ips/40592
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/simple-ads-manager
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-simple-ads-manager-multiple-vulnerabilities-2-6-96/
- https://www.exploit-db.com/exploits/36615
- https://nvd.nist.gov/vuln/detail/CVE-2015-2826
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:PHP:WP-SIMPLE-ADS-MGR-MUL.html
- https://seclists.org/oss-sec/2015/q3/13
- https://advisories.checkpoint.com/defense/advisories/public/2015/cpai-2015-1225.html/
