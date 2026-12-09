---
title: WordPress Kubio plugin kubio-site-edit-iframe-preview 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: wordpress
product: WordPress
published: '2025-03-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nN2m_pw3T6W26MeehKu26Lfa_MmbK1_J8IfdX7gKVX6-Pa7BtuLfpaxv_4pemPOF1ZK7q3RF-xAl9DQ2fxCcBdsDQx3sortzM5BdAM-K0Bz5LfTnXAxF_qAVqsJDYwFeQaG8rJR5cw
references:
- https://www.exploit-db.com/exploits/52125
- https://wpscan.com/vulnerability/46351aee-a406-47b7-97c8-510116565b29/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/kubio/kubio-ai-page-builder-251-unauthenticated-local-file-inclusion
- https://cn-sec.com/archives/3907199.html
- https://github.com/0xWhoami35/CVE-2025-2294
- https://vuldb.com/vuln/301811
- https://www.sentinelone.com/vulnerability-database/cve-2026-5427/
- https://www.pluginvulnerabilities.com/2025/04/08/wordpress-security-providers-failing-to-warn-about-vulnerability-in-plugin-hacker-likely-targetting/
---

# WordPress Kubio plugin kubio-site-edit-iframe-preview 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nN2m_pw3T6W26MeehKu26Lfa_MmbK1_J8IfdX7gKVX6-Pa7BtuLfpaxv_4pemPOF1ZK7q3RF-xAl9DQ2fxCcBdsDQx3sortzM5BdAM-K0Bz5LfTnXAxF_qAVqsJDYwFeQaG8rJR5cw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：WordPress
- **收录日期**：2025-03-31
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/52125
- https://wpscan.com/vulnerability/46351aee-a406-47b7-97c8-510116565b29/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/kubio/kubio-ai-page-builder-251-unauthenticated-local-file-inclusion
- https://cn-sec.com/archives/3907199.html
- https://github.com/0xWhoami35/CVE-2025-2294
- https://vuldb.com/vuln/301811
- https://www.sentinelone.com/vulnerability-database/cve-2026-5427/
- https://www.pluginvulnerabilities.com/2025/04/08/wordpress-security-providers-failing-to-warn-about-vulnerability-in-plugin-hacker-likely-targetting/
