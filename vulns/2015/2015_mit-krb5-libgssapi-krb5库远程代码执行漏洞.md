---
title: MIT krb5 libgssapi_krb5库远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: MIT krb5 libgssapi_krb5
published: '2015-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ScbvoIg11MAA2hQk1FOz9C_NHrIRBZJl3lQw3nx-XJeItZlder1InVpuYg_j39olFfzJ-s7_aPz6WkcE5YP-fstsm2ajQ3V_5YI
references:
- https://nvd.nist.gov/vuln/detail/CVE-2014-5352
- http://web.mit.edu/kerberos/advisories/MITKRB5-SA-2015-001.txt
- https://web.mit.edu/kerberos/advisories/
- https://www.cnblogs.com/mrhonest/p/10910344.html
- https://ubuntu.com/security/CVE-2014-5352
- https://bugs.gentoo.org/show_bug.cgi?id=CVE-2014-5352
- https://www.kb.cert.org/vuls/id/419344
- https://avd.aliyun.com/detail?id=AVD-2014-4342
---

# MIT krb5 libgssapi_krb5库远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ScbvoIg11MAA2hQk1FOz9C_NHrIRBZJl3lQw3nx-XJeItZlder1InVpuYg_j39olFfzJ-s7_aPz6WkcE5YP-fstsm2ajQ3V_5YI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：MIT krb5 libgssapi_krb5
- **收录日期**：2015-02-19
- **PoC 状态**：Not yet public

## 描述

MIT Kerberos 5（又名krb5）是美国麻省理工学院（MIT）开发的一套网络认证协议，它采用客户端/服务器结构，并且客户端和服务器端均可对对方进行身份认证（即双重验证），可防止窃听、防止replay攻击等。 MIT Kerberos 5的libgssapi_krb5库中的lib/gssapi/krb5/process_context_token.c文件中的‘krb5_gss_process_context_token’函数存在安全漏洞，该漏洞源于程序没有正确处理security-context。远程攻击者可借助特制的GSSAPI流量利用该漏洞造成拒绝服务（释放后重用和双重释放，守护进程崩溃），或执行任意代码。以下版本受到影响：MIT Kerberos 5 1.11.5及之前版本，1.12.x版本至1.12.2版本，1.13.1之前1.13.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2014-5352
- http://web.mit.edu/kerberos/advisories/MITKRB5-SA-2015-001.txt
- https://web.mit.edu/kerberos/advisories/
- https://www.cnblogs.com/mrhonest/p/10910344.html
- https://ubuntu.com/security/CVE-2014-5352
- https://bugs.gentoo.org/show_bug.cgi?id=CVE-2014-5352
- https://www.kb.cert.org/vuls/id/419344
- https://avd.aliyun.com/detail?id=AVD-2014-4342
