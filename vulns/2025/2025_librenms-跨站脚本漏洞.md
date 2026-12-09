---
title: LibreNMS 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: librenms
product: LibreNMS
published: '2025-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-bpJ0jSGCxZwfQ-8WqYrvH4kbASV-maaFvUrmMrrya2VRn6TpOZ4LfjkB3yjYe-62Q8qwmDm
references:
- https://avd.aliyun.com/detail?id=AVD-2024-47524
- https://cve.imfht.com/detail/CVE-2024-49764
- https://www.knowsafe.com/ti/info/0/992862
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-81232
- https://vulners.com/cnnvd/CNNVD-202411-2062
- https://avd.aliyun.com/detail?id=AVD-2023-48295
- https://www.sxxdckj.com/cms/a/LibreNMS-kua-zhan-jue-ben-lou-dong-CNVD-2022-81234.html
- https://avd.aliyun.com/detail?id=AVD-2024-49754
- https://db.gcve.eu/vuln/cnvd-2022-81242
- https://www.sxxdckj.com/cms/a/LibreNMS-kua-zhan-jue-ben-lou-dong-CNVD-2022-81242.html
- https://github.com/advisories/GHSA-325v-g5vx-whxc
- https://projectblack.io/blog/librenms-authenticated-rce-and-xss/
- https://nvd.nist.gov/vuln/detail/CVE-2025-47931
- https://github.com/advisories/GHSA-6xmx-xr9p-58p7
- https://community.librenms.org/t/vulnerability-report-cross-site-scripting-xss-in-the-api-access-page/15431
- https://nvd.nist.gov/vuln/detail/CVE-2024-51495
- https://security.snyk.io/vuln/SNYK-PHP-LIBRENMSLIBRENMS-5905994
- https://nvd.nist.gov/vuln/detail/CVE-2026-2728
---

# LibreNMS 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-bpJ0jSGCxZwfQ-8WqYrvH4kbASV-maaFvUrmMrrya2VRn6TpOZ4LfjkB3yjYe-62Q8qwmDm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：LibreNMS
- **收录日期**：2025-01-19
- **PoC 状态**：Not yet public

## 描述

LibreNMS是LibreNMS社区的一套基于PHP和MySQL的开源网络监控系统。该系统具有自定义警报、自动发现网络环境和自动更新等特点。 LibreNMS 24.11.0及之前版本存在跨站脚本漏洞，该漏洞源于/device/$DEVICE_ID/edit中的参数display会导致存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-47524
- https://cve.imfht.com/detail/CVE-2024-49764
- https://www.knowsafe.com/ti/info/0/992862
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-81232
- https://vulners.com/cnnvd/CNNVD-202411-2062
- https://avd.aliyun.com/detail?id=AVD-2023-48295
- https://www.sxxdckj.com/cms/a/LibreNMS-kua-zhan-jue-ben-lou-dong-CNVD-2022-81234.html
- https://avd.aliyun.com/detail?id=AVD-2024-49754
- https://db.gcve.eu/vuln/cnvd-2022-81242
- https://www.sxxdckj.com/cms/a/LibreNMS-kua-zhan-jue-ben-lou-dong-CNVD-2022-81242.html
- https://github.com/advisories/GHSA-325v-g5vx-whxc
- https://projectblack.io/blog/librenms-authenticated-rce-and-xss/
- https://nvd.nist.gov/vuln/detail/CVE-2025-47931
- https://github.com/advisories/GHSA-6xmx-xr9p-58p7
- https://community.librenms.org/t/vulnerability-report-cross-site-scripting-xss-in-the-api-access-page/15431
- https://nvd.nist.gov/vuln/detail/CVE-2024-51495
- https://security.snyk.io/vuln/SNYK-PHP-LIBRENMSLIBRENMS-5905994
- https://nvd.nist.gov/vuln/detail/CVE-2026-2728
