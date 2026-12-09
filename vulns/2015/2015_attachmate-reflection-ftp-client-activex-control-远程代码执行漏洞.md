---
title: Attachmate Reflection FTP Client ActiveX Control 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: FTP
published: '2015-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Qa88NEiXAtFCr_JRtcJ2o5Mz-oADnYunKnh6poxvaf01cyoYAlrEY-M2KxPv9oWLa-JCpvV5E3llZP_MC4-67WuCVbK1m_8GvtNkb5pWEo041INYnllYbZupDg0GlSpmB7k
references:
- https://avd.aliyun.com/detail?id=AVD-2014-0604
- https://cve.imfht.com/detail/CVE-2014-0605
- https://cve.imfht.com/detail/CVE-2014-0604
- https://www.zerodayinitiative.com/advisories/ZDI-14-289/
- https://www.cvedetails.com/cve/CVE-2014-0605/
- https://www.zerodayinitiative.com/advisories/ZDI-14-288/
- https://nvd.nist.gov/vuln/detail/CVE-2014-0603
- https://www.cve.org/CVERecord?id=CVE-2014-0604
- https://support.microfocus.com/kb/doc.php?id=7021676
- https://www.exploit-db.com/exploits/18119
---

# Attachmate Reflection FTP Client ActiveX Control 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qa88NEiXAtFCr_JRtcJ2o5Mz-oADnYunKnh6poxvaf01cyoYAlrEY-M2KxPv9oWLa-JCpvV5E3llZP_MC4-67WuCVbK1m_8GvtNkb5pWEo041INYnllYbZupDg0GlSpmB7k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：FTP
- **收录日期**：2015-02-06
- **PoC 状态**：Not yet public

## 描述

Attachmate Reflection是美国Attachmate公司的一套终端仿真软件。Attachmate Reflection FTP Client是其中的一个FTP客户端控件。 Attachmate Reflection FTP Client 14.1.429之前版本的rftpcom.dll ActiveX控件中存在安全漏洞。远程攻击者可借助‘GetGlobalSettings’或‘GetSiteProperties3’方法利用该漏洞造成拒绝服务（内存损坏），和执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2014-0604
- https://cve.imfht.com/detail/CVE-2014-0605
- https://cve.imfht.com/detail/CVE-2014-0604
- https://www.zerodayinitiative.com/advisories/ZDI-14-289/
- https://www.cvedetails.com/cve/CVE-2014-0605/
- https://www.zerodayinitiative.com/advisories/ZDI-14-288/
- https://nvd.nist.gov/vuln/detail/CVE-2014-0603
- https://www.cve.org/CVERecord?id=CVE-2014-0604
- https://support.microfocus.com/kb/doc.php?id=7021676
- https://www.exploit-db.com/exploits/18119
