---
title: Cisco IOS Smart Install远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: cisco
product: Cisco IOS
published: '2011-10-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xTavTEA7t19UhNP9lOY-1EIZWGebFlJ6LcYf1FhgKEmvaOVrqlzq00o0LGf0QDreFG0J9xTjm1bNG_F332YwAlDuZ6V0GubK9XE
references:
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20180328-smi2.html
- https://nvd.nist.gov/vuln/detail/CVE-2018-0171
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20180328-smi2
- https://www.tenable.com/plugins/nessus/56320
- https://bond-o.medium.com/cisco-smart-install-rce-d0cb58e752c0
- https://research.splunk.com/stories/cisco_smart_install_remote_code_execution_cve-2018-0171/
- https://www.rapid7.com/blog/post/2018/03/29/cisco-smart-install-smi-remote-code-execution-what-you-need-to-know/
- https://www.anquanke.com/post/id/105473
- https://ti.qianxin.com/uploads/2018/04/13/ea6867c31c88e3ddebcbd72fdabd5e8c.pdf
- https://blog.nsfocus.net/cve-2018-0171-2/
---

# Cisco IOS Smart Install远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xTavTEA7t19UhNP9lOY-1EIZWGebFlJ6LcYf1FhgKEmvaOVrqlzq00o0LGf0QDreFG0J9xTjm1bNG_F332YwAlDuZ6V0GubK9XE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Cisco IOS
- **收录日期**：2011-10-04
- **PoC 状态**：Not yet public

## 描述

Cisco的网际操作系统(IOS)是一个网际互连优化的复杂操作系统。Cisco IOS的Smart Install功能在实现上存在漏洞，远程非法攻击者可利用此漏洞在受影响设备上执行任意代码。此漏洞源于运行Cisco IOS Software的Cisco Catalyst Switches中的Smart Install功能，Smart Install使用TCP端口4786进行通信，要触发此漏洞需要完整的TCP三方握手的连接。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20180328-smi2.html
- https://nvd.nist.gov/vuln/detail/CVE-2018-0171
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20180328-smi2
- https://www.tenable.com/plugins/nessus/56320
- https://bond-o.medium.com/cisco-smart-install-rce-d0cb58e752c0
- https://research.splunk.com/stories/cisco_smart_install_remote_code_execution_cve-2018-0171/
- https://www.rapid7.com/blog/post/2018/03/29/cisco-smart-install-smi-remote-code-execution-what-you-need-to-know/
- https://www.anquanke.com/post/id/105473
- https://ti.qianxin.com/uploads/2018/04/13/ea6867c31c88e3ddebcbd72fdabd5e8c.pdf
- https://blog.nsfocus.net/cve-2018-0171-2/
