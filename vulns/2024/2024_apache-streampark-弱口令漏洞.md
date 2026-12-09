---
title: Apache StreamPark 弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: apache
product: Apache StreamPark
published: '2024-12-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7q8wcRhup1LzaWVx3GBKgyGjvM3Uavk-TF0Vgf1Z6Tl1DQIVxIsEMAm-DaE-hh33OGSBsHJ5r7yQ-w
references:
- https://www.secevery.com/toBugInfo?id=1864262094591672321
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-31388
- https://avd.aliyun.com/detail?id=AVD-2023-1661544
- https://nvd.nist.gov/vuln/detail/CVE-2025-53960
- https://github.com/advisories/GHSA-3hg2-rh4r-8qf6
- https://securityonline.info/apache-streampark-flaw-risks-data-decryption-token-forgery-via-hard-coded-key-and-aes-ecb-mode/
- https://lists.apache.org/thread/kdntmzyzrco75x9q6mc6s8lty1fxmog1
- https://avd.aliyun.com/detail?id=AVD-2025-54947
- https://www.anquanke.com/post/id/313768
---

# Apache StreamPark 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7q8wcRhup1LzaWVx3GBKgyGjvM3Uavk-TF0Vgf1Z6Tl1DQIVxIsEMAm-DaE-hh33OGSBsHJ5r7yQ-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Apache StreamPark
- **收录日期**：2024-12-04
- **PoC 状态**：Not yet public

## 描述

弱口令漏洞指的是系统中使用了简单、容易猜测或常见的密码，导致攻击者可以通过猜测或暴力破解的方式轻易获取账户权限，进而访问或控制受影响的系统资源。这种漏洞通常由于缺乏有效的密码策略或用户对安全意识的忽视造成。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1864262094591672321
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-31388
- https://avd.aliyun.com/detail?id=AVD-2023-1661544
- https://nvd.nist.gov/vuln/detail/CVE-2025-53960
- https://github.com/advisories/GHSA-3hg2-rh4r-8qf6
- https://securityonline.info/apache-streampark-flaw-risks-data-decryption-token-forgery-via-hard-coded-key-and-aes-ecb-mode/
- https://lists.apache.org/thread/kdntmzyzrco75x9q6mc6s8lty1fxmog1
- https://avd.aliyun.com/detail?id=AVD-2025-54947
- https://www.anquanke.com/post/id/313768
