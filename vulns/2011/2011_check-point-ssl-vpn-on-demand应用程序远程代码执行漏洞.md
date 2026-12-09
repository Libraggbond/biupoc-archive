---
title: Check Point SSL VPN On-Demand应用程序远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: ssl
published: '2011-10-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IXDHwykUxTNBzNpxLzWRDZlfTffHr8VzERHy_50IobeB7t5QGNMYEFQhES-kkLNbxt4wTnjI8rrcu-iDEZPAPXEmAV2u763ywckAfJXaqQiHwja54RwZYNKGxXc
references:
- https://qkl.seebug.org/vuldb/ssvid-20508
- https://security.zone.ci/aliyun/ali_nvd/212798.html
- https://www.nsfocus.net/vulndb/17508
- https://www.hkcert.org/tc/security-bulletin/check-point-ssl-vpn-on-demand-applications-unspecified-vulnerability
- https://security.zone.ci/vulns/ys/310809.html
- https://www.hkcert.org/tc/security-bulletin/check-point-ssl-vpn-on-demand-applications-remote-code-execution-vulnerability
- https://www.hkcert.org/security-bulletin/check-point-ssl-vpn-on-demand-applications-remote-code-execution-vulnerability
- https://www.cvedetails.com/cve/CVE-2011-1827/
- https://vulners.com/cve/CVE-2011-1827
- https://seclists.org/fulldisclosure/2011/Aug/86
---

# Check Point SSL VPN On-Demand应用程序远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IXDHwykUxTNBzNpxLzWRDZlfTffHr8VzERHy_50IobeB7t5QGNMYEFQhES-kkLNbxt4wTnjI8rrcu-iDEZPAPXEmAV2u763ywckAfJXaqQiHwja54RwZYNKGxXc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：ssl
- **收录日期**：2011-10-05
- **PoC 状态**：Not yet public

## 描述

多个Check Point SSL VPN on-demand应用程序在实现上存在远程代码执行漏洞，远程攻击者可利用此漏洞以当前用户权限执行任意代码或造成拒绝服务。 此漏洞源于helper应用程序(例如，"Check Point Deployment Agent" ActiveX控件)中的质量问题，攻击者可以从"可靠的"Java小程序或ActiveX控件访问不安全的方法，并通过这些功能控制信任正确签名的Java小程序或ActiveX控件的所有客户端系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-20508
- https://security.zone.ci/aliyun/ali_nvd/212798.html
- https://www.nsfocus.net/vulndb/17508
- https://www.hkcert.org/tc/security-bulletin/check-point-ssl-vpn-on-demand-applications-unspecified-vulnerability
- https://security.zone.ci/vulns/ys/310809.html
- https://www.hkcert.org/tc/security-bulletin/check-point-ssl-vpn-on-demand-applications-remote-code-execution-vulnerability
- https://www.hkcert.org/security-bulletin/check-point-ssl-vpn-on-demand-applications-remote-code-execution-vulnerability
- https://www.cvedetails.com/cve/CVE-2011-1827/
- https://vulners.com/cve/CVE-2011-1827
- https://seclists.org/fulldisclosure/2011/Aug/86
