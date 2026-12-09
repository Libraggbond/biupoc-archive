---
title: Lychee存在路径遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: ''
product: Lychee
published: '2025-06-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gnYm4dp11p6HFKPXKilMm6H2n-HbMI2sV_NEViAAK1D30V-UA4bN94JrV-3AkCvGdHDlzzpAb5XH
references:
- https://github.com/LycheeOrg/Lychee/security/advisories/GHSA-6rj9-gm78-vhf9
- https://www.sentinelone.com/vulnerability-database/cve-2025-50202/
- https://avd.aliyun.com/detail?id=AVD-2025-50202
- https://blog.csdn.net/m0_50125527/article/details/148902059
- https://www.cve.org/CVERecord?id=CVE-2025-50202
- https://www.gm7.org/archives/1850
- https://app.opencve.io/cve/?product=lychee&vendor=lycheeorg
---

# Lychee存在路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gnYm4dp11p6HFKPXKilMm6H2n-HbMI2sV_NEViAAK1D30V-UA4bN94JrV-3AkCvGdHDlzzpAb5XH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：Lychee
- **收录日期**：2025-06-18
- **PoC 状态**：Not yet public

## 描述

Lychee >= 6.6.6, < 6.6.10组件存在路径遍历漏洞，由于未对用户输入进行充分过滤，攻击者可通过构造特殊路径读取服务器上的任意文件，包括环境变量、Nginx日志和配置文件等敏感信息。该漏洞利用门槛低且危害严重，可导致服务器核心配置和用户隐私数据泄露。建议所有使用受影响版本的用户立即升级至6.6.10修复版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/LycheeOrg/Lychee/security/advisories/GHSA-6rj9-gm78-vhf9
- https://www.sentinelone.com/vulnerability-database/cve-2025-50202/
- https://avd.aliyun.com/detail?id=AVD-2025-50202
- https://blog.csdn.net/m0_50125527/article/details/148902059
- https://www.cve.org/CVERecord?id=CVE-2025-50202
- https://www.gm7.org/archives/1850
- https://app.opencve.io/cve/?product=lychee&vendor=lycheeorg
