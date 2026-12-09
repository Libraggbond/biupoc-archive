---
title: Novell iPrint Client ‘nipplib.dll’ 远程代码执行漏洞
cve: ''
severity: 高危
type: 缓冲区溢出
vendor: ''
product: Novell iPrint Client
published: '2011-11-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_S05RVxrzKrCrUP9b0llBE3p0FYreiNmOy0F5l9fy94j7r31r18GfOCrMteG3MFED0bofdYYPg5Xlly6xwoH4Qcy5-5R_McqFFoeUXqyqj2zWRlqx9rkdQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2011-4186
- https://cve.imfht.com/detail/CVE-2011-3173
- https://support.microfocus.com/kb/doc.php?id=7008729
- https://nvd.nist.gov/vuln/detail/CVE-2011-1706
- https://www.hkcert.org/tc/security-bulletin/novell-iprint-client-multiple-remote-code-execution-vulnerabilities
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-3147
- https://avd.aliyun.com/detail?id=AVD-2011-4186
- https://zone.ci/aliyun/ali_nvd/211633.html
- https://cve.imfht.com/detail/CVE-2011-1705
- https://www.zerodayinitiative.com/advisories/ZDI-11-179/
---

# Novell iPrint Client ‘nipplib.dll’ 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_S05RVxrzKrCrUP9b0llBE3p0FYreiNmOy0F5l9fy94j7r31r18GfOCrMteG3MFED0bofdYYPg5Xlly6xwoH4Qcy5-5R_McqFFoeUXqyqj2zWRlqx9rkdQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：缓冲区溢出
- **影响产品**：Novell iPrint Client
- **收录日期**：2011-11-30
- **PoC 状态**：Not yet public

## 描述

Novell iPrint打印解决方案允许用户向网络打印机发送文档。Novell iPrint客户端在实现上存在漏洞，远程攻击者可利用此漏洞在受影响的应用程序上执行任意代码，造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2011-4186
- https://cve.imfht.com/detail/CVE-2011-3173
- https://support.microfocus.com/kb/doc.php?id=7008729
- https://nvd.nist.gov/vuln/detail/CVE-2011-1706
- https://www.hkcert.org/tc/security-bulletin/novell-iprint-client-multiple-remote-code-execution-vulnerabilities
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-3147
- https://avd.aliyun.com/detail?id=AVD-2011-4186
- https://zone.ci/aliyun/ali_nvd/211633.html
- https://cve.imfht.com/detail/CVE-2011-1705
- https://www.zerodayinitiative.com/advisories/ZDI-11-179/
