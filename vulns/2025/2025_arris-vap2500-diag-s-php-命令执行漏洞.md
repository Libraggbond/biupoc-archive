---
title: Arris VAP2500 /diag_s.php 命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: Arris VAP2500
published: '2025-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wz665oDE9W3YQ4j3WoSWAb_ujkaKiUMAezdB-V_4DsrJXaV0ETGx23I8Q061lJ2E80yR-gQtr48NVnXB7u4XS6-bOvsHAMs
references:
- https://avd.aliyun.com/detail?id=AVD-2024-5195
- https://www.ddpoc.com/DVB-2025-8987.html
- https://vuldb.com/vuln/265832
- https://nvd.nist.gov/vuln/detail/CVE-2024-5195
- https://github.com/advisories/GHSA-57fh-76pf-jqr3
- https://cve.imfht.com/detail/CVE-2024-5195?lang=en
- https://cvefeed.io/vuln/detail/CVE-2024-5195
- https://vuldb.com/?id.265832
- https://github.com/h0e4a0r1t/h0e4a0r1t.github.io/blob/master/2024/a%2B%26%5BE4%3Flp5%3Fk9_%3D%5D/ARRIS_VAP2500-RCE-diag_s.php.pdf
- https://cn-sec.com/archives/2360159.html
- https://zhuanlan.zhihu.com/p/675929235
- https://www.sxxdckj.com/cms/a/Arris-VAP2500-yuan-cheng-dai-ma-zhi-xing-lou-dong-CNVD-2023-62027.html
---

# Arris VAP2500 /diag_s.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wz665oDE9W3YQ4j3WoSWAb_ujkaKiUMAezdB-V_4DsrJXaV0ETGx23I8Q061lJ2E80yR-gQtr48NVnXB7u4XS6-bOvsHAMs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Arris VAP2500
- **收录日期**：2025-03-20
- **PoC 状态**：Not yet public

## 描述

Arris VAP2500 是一款视频网关和 WiFi信号增强器，用于扩展家庭网络覆盖范围和提供无线连接。然而，该设备存在一个远程代码执行漏洞，攻击者可以通过发送特制的请求注入恶意命令，进而在设备上执行任意代码，可能导致设备被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-5195
- https://www.ddpoc.com/DVB-2025-8987.html
- https://vuldb.com/vuln/265832
- https://nvd.nist.gov/vuln/detail/CVE-2024-5195
- https://github.com/advisories/GHSA-57fh-76pf-jqr3
- https://cve.imfht.com/detail/CVE-2024-5195?lang=en
- https://cvefeed.io/vuln/detail/CVE-2024-5195
- https://vuldb.com/?id.265832
- https://github.com/h0e4a0r1t/h0e4a0r1t.github.io/blob/master/2024/a%2B%26%5BE4%3Flp5%3Fk9_%3D%5D/ARRIS_VAP2500-RCE-diag_s.php.pdf
- https://cn-sec.com/archives/2360159.html
- https://zhuanlan.zhihu.com/p/675929235
- https://www.sxxdckj.com/cms/a/Arris-VAP2500-yuan-cheng-dai-ma-zhi-xing-lou-dong-CNVD-2023-62027.html
