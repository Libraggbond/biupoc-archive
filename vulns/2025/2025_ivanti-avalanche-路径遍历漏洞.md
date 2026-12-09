---
title: Ivanti Avalanche 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: ivanti
product: Ivanti Avalanche
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LTWGVFLyAYuO8WkLjU-ULi5s7dqLAbgbYZ5a6GIjBAcl8qmrNl4bzsTOg5ZVviiYvsW7IBl3hSaUn1Jf
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-15475
- https://avd.aliyun.com/detail?id=AVD-2024-27976
- https://nvd.nist.gov/vuln/detail/CVE-2024-24997
- https://github.com/tzwlhack/Vulnerability/blob/main/Ivanti%20Avalanche%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://ssd-disclosure.com/ssd-advisory-ivanti-avalanche-directory-traversal/
- https://threatprotect.qualys.com/2024/01/30/ivanti-avalanche-directory-traversal-vulnerability-cve-2023-41474/
- https://nvd.nist.gov/vuln/detail/CVE-2024-47010
- https://hub.ivanti.com/s/article/Security-Advisory-Ivanti-Avalanche-6-4-7-Multiple-CVEs
- https://github.com/JBalanza/CVE-2023-41474
- https://www.tenable.com/plugins/nessus/211473
---

# Ivanti Avalanche 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LTWGVFLyAYuO8WkLjU-ULi5s7dqLAbgbYZ5a6GIjBAcl8qmrNl4bzsTOg5ZVviiYvsW7IBl3hSaUn1Jf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Ivanti Avalanche
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Ivanti Avalanche是美国Ivanti公司的一套企业移动设备管理系统。该系统主要用于管理智能手机、平板电脑和条形码扫描仪等设备。 Ivanti Avalanche 6.4.7版本之前存在路径遍历漏洞，该漏洞源于包含一个路径遍历问题。允许远程未经身份验证的攻击者利用该漏洞可以泄露敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2025-15475
- https://avd.aliyun.com/detail?id=AVD-2024-27976
- https://nvd.nist.gov/vuln/detail/CVE-2024-24997
- https://github.com/tzwlhack/Vulnerability/blob/main/Ivanti%20Avalanche%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://ssd-disclosure.com/ssd-advisory-ivanti-avalanche-directory-traversal/
- https://threatprotect.qualys.com/2024/01/30/ivanti-avalanche-directory-traversal-vulnerability-cve-2023-41474/
- https://nvd.nist.gov/vuln/detail/CVE-2024-47010
- https://hub.ivanti.com/s/article/Security-Advisory-Ivanti-Avalanche-6-4-7-Multiple-CVEs
- https://github.com/JBalanza/CVE-2023-41474
- https://www.tenable.com/plugins/nessus/211473
