---
title: MIT Kerberos 5 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: MIT Kerberos 5
published: '2015-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_hymqwg67JgPHbISDUT0pjZ-lsvDEbUGYHVrOBikkxZT0Nkl3RepTGLrrggUcIVNqiYaGh9YnCWR232XH-jTYxRk
references:
- https://www.sentinelone.com/vulnerability-database/cve-2022-42898/
- https://www.cnblogs.com/mrhonest/p/10910344.html
- https://www.exploit-db.com/exploits/35606
- https://web.mit.edu/kerberos/krb5-1.10/
- https://security.gentoo.org/glsa/200704-02
- https://www.infocean.com/vulnerabilities-in-mit-kerberos-5/
- https://qkl.seebug.org/vuldb/ssvid-2190
- https://zone.ci/aliyun/ali_nonvd/298723.html
- https://nvd.nist.gov/vuln/detail/CVE-2003-0060
- https://cve.imfht.com/detail/CVE-2024-37371
---

# MIT Kerberos 5 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_hymqwg67JgPHbISDUT0pjZ-lsvDEbUGYHVrOBikkxZT0Nkl3RepTGLrrggUcIVNqiYaGh9YnCWR232XH-jTYxRk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：MIT Kerberos 5
- **收录日期**：2015-02-19
- **PoC 状态**：Not yet public

## 描述

MIT Kerberos 5（又名krb5）是美国麻省理工学院（MIT）开发的一套网络认证协议，它采用客户端/服务器结构，并且客户端和服务器端均可对对方进行身份认证（即双重验证），可防止窃听、防止replay攻击等。 MIT Kerberos 5的lib/rpc/auth_gssapi_misc.c文件中的‘auth_gssapi_unwrap_data’函数存在安全漏洞，该漏洞源于程序没有正确处理局部XDR声明。远程攻击者可借助畸形的XDR数据利用该漏洞造成拒绝服务（释放后重用和双重释放，守护进程崩溃）。以下版本受到影响：MIT Kerberos 5 1.11.5及之前版本，1.12.x版本至1.12.2版本，1.13.1之前1.13.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2022-42898/
- https://www.cnblogs.com/mrhonest/p/10910344.html
- https://www.exploit-db.com/exploits/35606
- https://web.mit.edu/kerberos/krb5-1.10/
- https://security.gentoo.org/glsa/200704-02
- https://www.infocean.com/vulnerabilities-in-mit-kerberos-5/
- https://qkl.seebug.org/vuldb/ssvid-2190
- https://zone.ci/aliyun/ali_nonvd/298723.html
- https://nvd.nist.gov/vuln/detail/CVE-2003-0060
- https://cve.imfht.com/detail/CVE-2024-37371
