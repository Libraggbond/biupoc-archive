---
title: Daniel Friesel feh '--wget-timestamp'远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: feh
published: '2011-05-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bAp832cYLYSIfk_GbpF4pIjNCaN1z3a2wIWTF9nbFHFIO-WfMGaISJ3uqgF-2ZK3dcS-Kzzn87CBbzmWOIxD0Zft20hKhoi4u9tKmwQhN1t6vX22hLE
references:
- https://nvd.nist.gov/vuln/detail/CVE-2010-2246
- https://cve.imfht.com/detail/CVE-2010-2246?lang=en
- https://security.gentoo.org/glsa/201110-08
- https://www.openwall.com/lists/oss-security/2010/06/25/4
- https://www.tenable.com/cve/CVE-2010-2246
- https://seclists.org/oss-sec/2010/q2/339
---

# Daniel Friesel feh '--wget-timestamp'远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bAp832cYLYSIfk_GbpF4pIjNCaN1z3a2wIWTF9nbFHFIO-WfMGaISJ3uqgF-2ZK3dcS-Kzzn87CBbzmWOIxD0Zft20hKhoi4u9tKmwQhN1t6vX22hLE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：feh
- **收录日期**：2011-05-27
- **PoC 状态**：Not yet public

## 描述

feh 是Linux命令行上的图像查看工具。 在--wget-timestamp选项启用时，feh 1.8之前版本中存在漏洞。远程攻击者可以借助URL中的shell元字符执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2010-2246
- https://cve.imfht.com/detail/CVE-2010-2246?lang=en
- https://security.gentoo.org/glsa/201110-08
- https://www.openwall.com/lists/oss-security/2010/06/25/4
- https://www.tenable.com/cve/CVE-2010-2246
- https://seclists.org/oss-sec/2010/q2/339
