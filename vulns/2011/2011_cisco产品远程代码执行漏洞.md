---
title: Cisco产品远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: cisco
product: Cisco
published: '2011-09-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EtPxqTJVPa2vlMwm6KMHdphGNYyJ8InJDt02h0M8S25m1TFRnFUIck_No4w5AjQDT7eAKss-2UzEdt-OE0c
references:
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-rce-4fverepv
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b
- https://www.secrss.com/articles/43698
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-rce-traversal-8bYndVrZ
- https://www.anquanke.com/post/id/306932
- https://bbs.kanxue.com/thread-271900.htm
- https://blog.nsfocus.net/cve-2018-0171-2/
- https://www.iotsec-zone.com/article/483
- https://cloud.tencent.com/developer/article/1946375
- https://www.anquanke.com/post/id/101446
- https://www.secrss.com/articles/24053
- https://www.iotsec-zone.com/article/428
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-rce-NKhnULJh
- https://www.anquanke.com/post/id/105473
- https://www.iotsec-zone.com/article/383
---

# Cisco产品远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EtPxqTJVPa2vlMwm6KMHdphGNYyJ8InJDt02h0M8S25m1TFRnFUIck_No4w5AjQDT7eAKss-2UzEdt-OE0c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Cisco
- **收录日期**：2011-09-19
- **PoC 状态**：Not yet public

## 描述

Cisco Unified Service Monitor和Cisco Unified Operations Manager是Cisco Unified Communications Management Suite中的产品，可持续监督Cisco Unified Communications System支持的活动呼叫。CiscoWorks LAN Management Solution是简化网络配置、管理、监督和维护的管理套装。多个思科产品在实现上存在远程代码执行漏洞。远程攻击者可通过TCP端口9002发送特制报文到受影响系统，执行受影响设备上的任意代码，可能造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-rce-4fverepv
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b
- https://www.secrss.com/articles/43698
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-rce-traversal-8bYndVrZ
- https://www.anquanke.com/post/id/306932
- https://bbs.kanxue.com/thread-271900.htm
- https://blog.nsfocus.net/cve-2018-0171-2/
- https://www.iotsec-zone.com/article/483
- https://cloud.tencent.com/developer/article/1946375
- https://www.anquanke.com/post/id/101446
- https://www.secrss.com/articles/24053
- https://www.iotsec-zone.com/article/428
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-rce-NKhnULJh
- https://www.anquanke.com/post/id/105473
- https://www.iotsec-zone.com/article/383
