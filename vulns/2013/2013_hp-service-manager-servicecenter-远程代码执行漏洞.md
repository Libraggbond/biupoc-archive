---
title: HP Service Manager/ServiceCenter 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: HP Service Manager ServiceCenter
published: '2013-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/399ITISI5bRmmiXVy9BHJmc7gHEMH0Cqgt_-PISCvaJHXrXDIt6gzy-m5a4vyHv8DNMCizYJTf4j0G_zwrkpXUHkQhi6pHgyXVGyP3Ly
references:
- https://pentest-tools.com/vulnerabilities-exploits/hp-service-manager-remote-command-execution-vulnerability_16613
- https://zone.ci/aliyun/ali_nvd/197972.html
- https://exchange.xforce.ibmcloud.com/vulnerabilities/86444
- https://www.cvedetails.com/product/15481/HP-Service-Manager.html?vendor_id=10
- https://cve.imfht.com/detail/CVE-2012-3251
- https://support.hp.com/cn-zh/document/ish_4725764-4751030-16
- https://avd.aliyun.com/detail?id=AVD-2013-4833
- https://www.hkcert.org/tc/security-bulletin/hp-service-manager-service-center-unspecified-security-bypass-vulnerability
- https://support.microfocus.com/kb/kmdoc.php?id=KM00408092&fileName=hp_man_SM7.11_P20_ReleaseNotes_pdf.pdf
- https://seclists.org/bugtraq/2013/Nov/
---

# HP Service Manager/ServiceCenter 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/399ITISI5bRmmiXVy9BHJmc7gHEMH0Cqgt_-PISCvaJHXrXDIt6gzy-m5a4vyHv8DNMCizYJTf4j0G_zwrkpXUHkQhi6pHgyXVGyP3Ly) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：HP Service Manager ServiceCenter
- **收录日期**：2013-11-29
- **PoC 状态**：Not yet public

## 描述

HP Service Manager和Service Center都是美国惠普（HP）公司的产品。Service Manager是一套服务台软件，该软件可支撑部署一套全面的IT服务管理（ITSM）系统，并将管理流程标准化。 HP Service Manager和ServiceCenter中存在远程代码执行漏洞。远程攻击者可利用该漏洞执行任意代码。以下版本受到影响：HP Service Manager 7.11，9.21，9.30，9.31，9.32；ServiceCenter 6.2.8。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/hp-service-manager-remote-command-execution-vulnerability_16613
- https://zone.ci/aliyun/ali_nvd/197972.html
- https://exchange.xforce.ibmcloud.com/vulnerabilities/86444
- https://www.cvedetails.com/product/15481/HP-Service-Manager.html?vendor_id=10
- https://cve.imfht.com/detail/CVE-2012-3251
- https://support.hp.com/cn-zh/document/ish_4725764-4751030-16
- https://avd.aliyun.com/detail?id=AVD-2013-4833
- https://www.hkcert.org/tc/security-bulletin/hp-service-manager-service-center-unspecified-security-bypass-vulnerability
- https://support.microfocus.com/kb/kmdoc.php?id=KM00408092&fileName=hp_man_SM7.11_P20_ReleaseNotes_pdf.pdf
- https://seclists.org/bugtraq/2013/Nov/
