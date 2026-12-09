---
title: ioQuake3引擎远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: ioQuake3引擎
published: '2011-08-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tsBu1fn-R3gtjhLKiQnqoccNl_4FCA963gXUEEPrlUOSBq26npwvxEUhRslvGixFOtOmw16GS-dTzBG_6-2UnNo
references:
- https://avd.aliyun.com/detail?id=AVD-2011-3012
- https://cve.imfht.com/detail/CVE-2011-3012?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2011-2764
- https://www.cvedetails.com/cve/CVE-2017-6903/
- https://bugzilla.redhat.com/show_bug.cgi?id=725951
- https://github.com/hackerhouse-opensource/hfioquake3_DoS
- https://security-tracker.debian.org/tracker/CVE-2011-2764
- https://ioquake3.org/ioquake3/ioquake3-security-notice-06-13-19-test-builds-possibly-compromised/
- https://www.urbanterror.info/forums/topic/27024-security-arbitrary-code-execution-in-recent-clients/
- https://vulert.com/vuln-db/debian-11-ioquake3-265276
---

# ioQuake3引擎远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tsBu1fn-R3gtjhLKiQnqoccNl_4FCA963gXUEEPrlUOSBq26npwvxEUhRslvGixFOtOmw16GS-dTzBG_6-2UnNo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：ioQuake3引擎
- **收录日期**：2011-08-10
- **PoC 状态**：Not yet public

## 描述

ioQuake3是雷神之锤3引擎的修改版本。 在World of Padman 1.2及早期版本，Tremulous 1.1.0版本以及ioUrbanTerror 2007-12-20中使用的ioQuake3引擎在写入quake3目录之前没有检查危险文件扩展名。远程攻击者可借助创建Trojan木马DLL文件的特制第三方插件执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2011-3012
- https://cve.imfht.com/detail/CVE-2011-3012?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2011-2764
- https://www.cvedetails.com/cve/CVE-2017-6903/
- https://bugzilla.redhat.com/show_bug.cgi?id=725951
- https://github.com/hackerhouse-opensource/hfioquake3_DoS
- https://security-tracker.debian.org/tracker/CVE-2011-2764
- https://ioquake3.org/ioquake3/ioquake3-security-notice-06-13-19-test-builds-possibly-compromised/
- https://www.urbanterror.info/forums/topic/27024-security-arbitrary-code-execution-in-recent-clients/
- https://vulert.com/vuln-db/debian-11-ioquake3-265276
