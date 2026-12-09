---
title: Monitorr /upload.php 路径存在任意文件上传漏洞
cve: ''
severity: 高危
type: 逻辑漏洞
vendor: monitorr
product: Monitorr
published: '2024-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QW375eHmEaxcJ-ZYxO2op1Os6Dd2GgQpokz7FVyrd_EqForrl3cb7DfegaY-kWHcAwobi8QGhM3t2nYfGfiqZcB95RvKiKNBL3w9Y-NX5n4Zac7w
references:
- https://www.sentinelone.com/vulnerability-database/cve-2020-28871/
- https://nvd.nist.gov/vuln/detail/CVE-2020-28871
- https://www.exploit-db.com/exploits/48980
- https://www.rapid7.com/db/modules/exploit/multi/http/monitorr_webshell_rce_cve_2020_28871/
- https://pentest-tools.com/vulnerabilities-exploits/monitorr-services-configuration-arbitrary-file-upload_22519
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2020/CVE-2020-28871.yaml
- https://cn-sec.com/archives/2427396.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-0713
- https://github.com/advisories/GHSA-v7gf-88v3-6c2x
- https://vulners.com/nuclei/NUCLEI:CVE-2024-0713
---

# Monitorr /upload.php 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QW375eHmEaxcJ-ZYxO2op1Os6Dd2GgQpokz7FVyrd_EqForrl3cb7DfegaY-kWHcAwobi8QGhM3t2nYfGfiqZcB95RvKiKNBL3w9Y-NX5n4Zac7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：逻辑漏洞
- **影响产品**：Monitorr
- **收录日期**：2024-01-23
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2020-28871/
- https://nvd.nist.gov/vuln/detail/CVE-2020-28871
- https://www.exploit-db.com/exploits/48980
- https://www.rapid7.com/db/modules/exploit/multi/http/monitorr_webshell_rce_cve_2020_28871/
- https://pentest-tools.com/vulnerabilities-exploits/monitorr-services-configuration-arbitrary-file-upload_22519
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2020/CVE-2020-28871.yaml
- https://cn-sec.com/archives/2427396.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-0713
- https://github.com/advisories/GHSA-v7gf-88v3-6c2x
- https://vulners.com/nuclei/NUCLEI:CVE-2024-0713
