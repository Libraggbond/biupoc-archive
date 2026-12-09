---
title: Novell Access Manager管理控制台getEntry()方式任意文件上传漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: Novell Access Manager
published: '2010-06-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/n618REu5QD1F5Uea5wwkM_J6WAg6Z_lp0pENTusm9ze92cxseLtpF1jzU-u8yn-W2NrPNwuIYw8haKyUQhV6LTL8cFZRNu3sRXa07kQR5Z5eQdnsBMJnMm3DvQPHBSFrnz6te0aVdQ
references:
- https://cve.imfht.com/detail/CVE-2010-0284
- https://www.hkcert.org/security-bulletin/novell-access-manager-administration-console-file-upload-vulnerability
- https://www.hkcert.org/tc/security-bulletin/novell-access-manager-administration-console-file-upload-vulnerability
- https://exchange.xforce.ibmcloud.com/vulnerabilities/59528
- https://vuldb.com/zh/vuln/53710
- https://vuldb.com/es/vuln/53710
- https://cve.imfht.com/detail/CVE-2010-0284?lang=en
---

# Novell Access Manager管理控制台getEntry()方式任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n618REu5QD1F5Uea5wwkM_J6WAg6Z_lp0pENTusm9ze92cxseLtpF1jzU-u8yn-W2NrPNwuIYw8haKyUQhV6LTL8cFZRNu3sRXa07kQR5Z5eQdnsBMJnMm3DvQPHBSFrnz6te0aVdQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Novell Access Manager
- **收录日期**：2010-06-19
- **PoC 状态**：Not yet public

## 描述

Novell Access Manager是新一代的访问管理解决方案。 Novell Access Manager管理控制台的PortalModuleInstallManager组件中存在任意文件上传漏洞。在nps.jar的servlet中，由于没有正确地对参数过滤“../”目录遍历串，攻击者可以指定任意文件名对其上传任意内容。成功攻击可以导致以服务的权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2010-0284
- https://www.hkcert.org/security-bulletin/novell-access-manager-administration-console-file-upload-vulnerability
- https://www.hkcert.org/tc/security-bulletin/novell-access-manager-administration-console-file-upload-vulnerability
- https://exchange.xforce.ibmcloud.com/vulnerabilities/59528
- https://vuldb.com/zh/vuln/53710
- https://vuldb.com/es/vuln/53710
- https://cve.imfht.com/detail/CVE-2010-0284?lang=en
