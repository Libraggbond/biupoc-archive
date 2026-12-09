---
title: Cisco Adaptive Security Appliance Software 远程代码执行漏洞
cve: ''
severity: 高危
type: 缓冲区溢出
vendor: cisco
product: Cisco Adaptive Security Appliance
published: '2016-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RG5WSxTx5R52kvnkCvtlpaQCMYUT3HqOcZmoe70xbRLUWhqeBXcHH7rL--CmK_AJSfBn9f5aDw8DyNixPQcL24ElEzXa8cj2XguObyWZXSBo8axg8XOaHRalUJc
references:
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-webvpn-z5xP8EUB
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20180129-asa1
- https://nvd.nist.gov/vuln/detail/CVE-2018-0101
- https://www.h3c.com/cn/d_201608/949025_30003_0.htm
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asa-ssh-rce-gRAuPEUF
- https://zhuanlan.zhihu.com/p/34708382
- https://www.anquanke.com/post/id/96705
- https://avd.aliyun.com/detail?id=AVD-2016-6366
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-rce-FLsNXF4h
- https://nvd.nist.gov/vuln/detail/CVE-2025-20333
---

# Cisco Adaptive Security Appliance Software 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RG5WSxTx5R52kvnkCvtlpaQCMYUT3HqOcZmoe70xbRLUWhqeBXcHH7rL--CmK_AJSfBn9f5aDw8DyNixPQcL24ElEzXa8cj2XguObyWZXSBo8axg8XOaHRalUJc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：缓冲区溢出
- **影响产品**：Cisco Adaptive Security Appliance
- **收录日期**：2016-08-19
- **PoC 状态**：Not yet public

## 描述

Cisco Adaptive Security Appliances（ASA，自适应安全设备）Software是美国思科（Cisco）公司的一套运行于防火墙中的操作系统。 Cisco ASA Software 9.4.2.3及之前的版本中的Simple Network Management Protocol(SNMP)代码存在远程代码执行漏洞。远程攻击者可通过发送IPv4 SNMP数据包利用该漏洞执行任意代码。运行该软件的以下产品受到影响：Cisco ASA 5500 Series Adaptive Security Appliances,Cisco ASA 5500-X Series Next-Generation Firewalls,Cisco ASA Services Module for Cisco Catalyst 6500 Series Switches and Cisco 7600 Series Routers,Cisco ASA 1000V Cloud Firewall,Cisco Adaptive Security Virtual Appliance (ASAv),Cisco Firepower 4100 Series,Cisco Firepower Threat Defense Software,Cisco Firewall Services Module (FWSM),Cisco Industrial Security Appliance 3000,Cisco PIX Firewalls。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-webvpn-z5xP8EUB
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20180129-asa1
- https://nvd.nist.gov/vuln/detail/CVE-2018-0101
- https://www.h3c.com/cn/d_201608/949025_30003_0.htm
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asa-ssh-rce-gRAuPEUF
- https://zhuanlan.zhihu.com/p/34708382
- https://www.anquanke.com/post/id/96705
- https://avd.aliyun.com/detail?id=AVD-2016-6366
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-rce-FLsNXF4h
- https://nvd.nist.gov/vuln/detail/CVE-2025-20333
