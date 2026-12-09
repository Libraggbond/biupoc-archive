---
title: IBM Aspera Console 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM Aspera Console
published: '2025-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_v7_QqZM76DRqbNDKfQc8pL1OZVYGbjTkNK_lJkQYxSJcAcvN8nPUgJQp6JJ4J75pKYqof1zs5Z_V2d2dd69hw
references:
- https://www.ibm.com/support/pages/security-bulletin-ibm-aspera-console-has-addressed-cross-site-scripting-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2022-43850
- https://nvd.nist.gov/vuln/detail/CVE-2022-43850
- https://cve.imfht.com/detail/CVE-2022-43850
- https://www.nsfocus.net/vulndb/100729
- https://www.ibm.com/support/pages/security-bulletin-multiple-vulnerabilities-ibm-aspera-console-2
- https://cve.imfht.com/detail/CVE-2022-43384
- https://www.nsfocus.net/vulndb/91580
- https://zone.ci/aliyun/ali_nvd/305131.html
- https://www.sxxdckj.com/cms/a/IBM-Aspera-Console-kua-zhan-jue-ben-lou-dong.html
---

# IBM Aspera Console 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_v7_QqZM76DRqbNDKfQc8pL1OZVYGbjTkNK_lJkQYxSJcAcvN8nPUgJQp6JJ4J75pKYqof1zs5Z_V2d2dd69hw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM Aspera Console
- **收录日期**：2025-04-17
- **PoC 状态**：Not yet public

## 描述

IBM Aspera Console是美国国际商业机器（IBM）公司的一个基于 Web 的应用程序。允许用户集中管理、监控和控制 Aspera 服务器（节点）和传输。 IBM Aspera Console 3.4.4及之前版本存在跨站脚本漏洞，该漏洞源于允许嵌入任意JavaScript代码，可能导致凭据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ibm.com/support/pages/security-bulletin-ibm-aspera-console-has-addressed-cross-site-scripting-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2022-43850
- https://nvd.nist.gov/vuln/detail/CVE-2022-43850
- https://cve.imfht.com/detail/CVE-2022-43850
- https://www.nsfocus.net/vulndb/100729
- https://www.ibm.com/support/pages/security-bulletin-multiple-vulnerabilities-ibm-aspera-console-2
- https://cve.imfht.com/detail/CVE-2022-43384
- https://www.nsfocus.net/vulndb/91580
- https://zone.ci/aliyun/ali_nvd/305131.html
- https://www.sxxdckj.com/cms/a/IBM-Aspera-Console-kua-zhan-jue-ben-lou-dong.html
