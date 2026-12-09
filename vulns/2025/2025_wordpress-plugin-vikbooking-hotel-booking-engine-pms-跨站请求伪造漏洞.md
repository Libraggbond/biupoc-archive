---
title: WordPress plugin VikBooking Hotel Booking Engine & PMS 跨站请求伪造漏洞
cve: ''
severity: 高危
type: CSRF
vendor: wordpress
product: VikBooking
published: '2025-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GQRrUFtQCsDgCe1yaM8QuEotiUAJJ-7nwFTpDUL1LpNZz-KBUKYMy4KWDRLpTX2Kkg9zfud2X34UMJRp7cIRqdeD6kfVbt_bLdladxtoXTvIM8wVjihOIosqwFM0xbhKc7I
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/vikbooking/vikbooking-hotel-booking-engine-pms-172-cross-site-request-forgery-to-authenticated-subscriber-arbitrary-file-upload
- https://wpscan.com/vulnerability/28d8431c-b944-443b-9081-ee340d372d80/
- https://patchstack.com/database/wordpress/plugin/vikbooking/vulnerability/wordpress-vikbooking-hotel-booking-engine-pms-plugin-1-7-2-csrf-to-settings-change-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2023-32501
- https://www.knowsafe.com/ti/info/0/993171
- https://zone.ci/aliyun/ali_nvd/15195.html
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-vikbooking-hotel-booking-engine-pms-multiple-cross-site-request-forgery-vulnerabilities-1-5-12/
- https://nvd.nist.gov/vuln/detail/CVE-2023-25707
- https://wpscan.com/vulnerability/d49aabf2-c5a1-4638-a558-e71801b12f01/
- https://github.com/advisories/GHSA-q742-8q6j-9cvw
---

# WordPress plugin VikBooking Hotel Booking Engine & PMS 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GQRrUFtQCsDgCe1yaM8QuEotiUAJJ-7nwFTpDUL1LpNZz-KBUKYMy4KWDRLpTX2Kkg9zfud2X34UMJRp7cIRqdeD6kfVbt_bLdladxtoXTvIM8wVjihOIosqwFM0xbhKc7I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：CSRF
- **影响产品**：VikBooking
- **收录日期**：2025-01-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin VikBooking Hotel Booking Engine & PMS 1.7.2及之前版本存在跨站请求伪造漏洞，该漏洞源于随机数验证不当，攻击者可能实现远程代码执行攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/vikbooking/vikbooking-hotel-booking-engine-pms-172-cross-site-request-forgery-to-authenticated-subscriber-arbitrary-file-upload
- https://wpscan.com/vulnerability/28d8431c-b944-443b-9081-ee340d372d80/
- https://patchstack.com/database/wordpress/plugin/vikbooking/vulnerability/wordpress-vikbooking-hotel-booking-engine-pms-plugin-1-7-2-csrf-to-settings-change-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2023-32501
- https://www.knowsafe.com/ti/info/0/993171
- https://zone.ci/aliyun/ali_nvd/15195.html
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-vikbooking-hotel-booking-engine-pms-multiple-cross-site-request-forgery-vulnerabilities-1-5-12/
- https://nvd.nist.gov/vuln/detail/CVE-2023-25707
- https://wpscan.com/vulnerability/d49aabf2-c5a1-4638-a558-e71801b12f01/
- https://github.com/advisories/GHSA-q742-8q6j-9cvw
