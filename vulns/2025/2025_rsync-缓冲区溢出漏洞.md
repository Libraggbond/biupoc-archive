---
title: Rsync 缓冲区溢出漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: ''
product: Rsync
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wp7L9ReRrgHZ8LctFZct0Z7bAJn3vd_KESen6LRZ5zjBhcnpKWSU8kAd5iOkE07TU9J5AIHe
references:
- https://cloud.tencent.com/developer/article/2490927
- https://net.xju.edu.cn/info/1158/1700.htm
- https://blog.nsfocus.net/cve-2024-12084-cve-2024-12085/
- https://www.venustech.com.cn/new_type/aqtg/20250117/28292.html
- https://www.secrss.com/articles/74932
- https://www.anquanke.com/post/id/303567
- https://www.deepin.org/zh/rsync-vulnerability-announcement/
- https://access.redhat.com/security/cve/cve-2024-12084
- https://nvd.nist.gov/vuln/detail/cve-2024-12084
- https://kb.cert.org/vuls/id/952657
- https://github.com/google/security-research/security/advisories/GHSA-p5pg-x43v-mvqj
- https://nsfocusglobal.com/rsync-buffer-overflow-and-information-disclosure-vulnerability-cve-2024-12084-cve-2024-12085-notification/
---

# Rsync 缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wp7L9ReRrgHZ8LctFZct0Z7bAJn3vd_KESen6LRZ5zjBhcnpKWSU8kAd5iOkE07TU9J5AIHe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Rsync
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

缓冲区溢出漏洞是由于程序在处理输入数据时未能正确控制内存缓冲区的写入量，导致超出其分配的内存空间，从而引发溢出。这种类型的漏洞通常发生在程序对用户输入或数据包处理不当的情况下，攻击者可以通过精心构造的输入数据，使得程序执行非预期的代码路径，造成程序崩溃、数据泄露或执行任意代码等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/2490927
- https://net.xju.edu.cn/info/1158/1700.htm
- https://blog.nsfocus.net/cve-2024-12084-cve-2024-12085/
- https://www.venustech.com.cn/new_type/aqtg/20250117/28292.html
- https://www.secrss.com/articles/74932
- https://www.anquanke.com/post/id/303567
- https://www.deepin.org/zh/rsync-vulnerability-announcement/
- https://access.redhat.com/security/cve/cve-2024-12084
- https://nvd.nist.gov/vuln/detail/cve-2024-12084
- https://kb.cert.org/vuls/id/952657
- https://github.com/google/security-research/security/advisories/GHSA-p5pg-x43v-mvqj
- https://nsfocusglobal.com/rsync-buffer-overflow-and-information-disclosure-vulnerability-cve-2024-12084-cve-2024-12085-notification/
