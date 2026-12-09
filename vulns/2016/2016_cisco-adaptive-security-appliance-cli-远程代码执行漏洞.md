---
title: Cisco Adaptive Security Appliance CLI 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: cisco
product: Cisco Adaptive Security Appliance
published: '2016-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vYA4XhkUlFIpdlIgMrtXrziy3Y-XrYE6DEa6wuzAjyjcn9FUcX0XG1AoDjRiRjop9R3MetjuJPx0zvToi2HOo4l55G6HO4i4lqCZljvjiWxPJmoUKboQBR8
references:
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20160817-asa-cli.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asa-ssh-rce-gRAuPEUF
- https://nvd.nist.gov/vuln/detail/CVE-2024-20329
- https://bst.cisco.com/quickview/bug/CSCwe93558
- https://www.tenable.com/plugins/nessus/209660
- https://cn-sec.com/archives/3311796.html
---

# Cisco Adaptive Security Appliance CLI 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vYA4XhkUlFIpdlIgMrtXrziy3Y-XrYE6DEa6wuzAjyjcn9FUcX0XG1AoDjRiRjop9R3MetjuJPx0zvToi2HOo4l55G6HO4i4lqCZljvjiWxPJmoUKboQBR8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Cisco Adaptive Security Appliance
- **收录日期**：2016-08-19
- **PoC 状态**：Not yet public

## 描述

Cisco Adaptive Security Appliances（ASA，自适应安全设备）Software是美国思科（Cisco）公司的一套运行于防火墙中的操作系统。 Cisco ASA Software 8.4(3)之前的版本中的command-line interface (CLI)解析器存在远程代码执行漏洞。本地攻击者可借助无效的CLI命令利用该漏洞获取权限。运行该软件的以下产品受到影响：Cisco ASA 5500 Series Adaptive Security Appliances，Cisco ASA 5500-X Series Next-Generation Firewalls，Cisco PIX Firewalls，Cisco Firewall Services Module (FWSM)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20160817-asa-cli.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asa-ssh-rce-gRAuPEUF
- https://nvd.nist.gov/vuln/detail/CVE-2024-20329
- https://bst.cisco.com/quickview/bug/CSCwe93558
- https://www.tenable.com/plugins/nessus/209660
- https://cn-sec.com/archives/3311796.html
