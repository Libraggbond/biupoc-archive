---
title: TPLINK-FW系列防火墙 /stok=/admin/ipgroup/upload_ipgroups 存在命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: tp-link
product: TPLINKFW
published: '2023-09-11 14:11:39'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Eh1t7bPDnEaZqG-2BOlt65kByJe_vy8JknFgzwR9FJdkageVJ-VFOICHpgGEStfuOEkwiwI3k__c7aA6a-uHfcduulkC5QGn9nK04fmg7ZzgbM8GLPM8Onzv1J4XMkhaD9M1i9GNjn_64jRMfg
references:
- https://github.com/tzwlhack/Vulnerability/blob/main/TP-Link%20TL-WR841N%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2020-35576%EF%BC%89.md
- https://avd.aliyun.com/detail?id=AVD-2017-15626
- https://www.tp-link.com/us/support/faq/4848/
- https://www.hkcert.org/tc/security-bulletin/tp-link-router-multiple-vulnerabilities_20260325
- https://www.cnvd.org.cn/flaw/show/CNVD-2018-02029
- https://thottysploity.github.io/posts/cve-2024-53375/
- https://www.forescout.com/blog/new-tp-link-router-vulnerabilities-a-primer-on-rooting-routers/
- https://www.tp-link.com/us/support/faq/4948/
- https://www.sentinelone.com/vulnerability-database/cve-2026-3227/
- https://www.informationsecurity.com.tw/article/article_detail.aspx?aid=12363
---

# TPLINK-FW系列防火墙 /stok=/admin/ipgroup/upload_ipgroups 存在命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Eh1t7bPDnEaZqG-2BOlt65kByJe_vy8JknFgzwR9FJdkageVJ-VFOICHpgGEStfuOEkwiwI3k__c7aA6a-uHfcduulkC5QGn9nK04fmg7ZzgbM8GLPM8Onzv1J4XMkhaD9M1i9GNjn_64jRMfg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：TPLINKFW
- **收录日期**：2023-09-11 14:11:39
- **PoC 状态**：Not yet public

## 描述

TPLink FW系列防火墙存在命令执行漏洞，同时防火墙存在telnetd，黑客可能开启telnetd服务直接远程连接进防火墙终端。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/tzwlhack/Vulnerability/blob/main/TP-Link%20TL-WR841N%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2020-35576%EF%BC%89.md
- https://avd.aliyun.com/detail?id=AVD-2017-15626
- https://www.tp-link.com/us/support/faq/4848/
- https://www.hkcert.org/tc/security-bulletin/tp-link-router-multiple-vulnerabilities_20260325
- https://www.cnvd.org.cn/flaw/show/CNVD-2018-02029
- https://thottysploity.github.io/posts/cve-2024-53375/
- https://www.forescout.com/blog/new-tp-link-router-vulnerabilities-a-primer-on-rooting-routers/
- https://www.tp-link.com/us/support/faq/4948/
- https://www.sentinelone.com/vulnerability-database/cve-2026-3227/
- https://www.informationsecurity.com.tw/article/article_detail.aspx?aid=12363
