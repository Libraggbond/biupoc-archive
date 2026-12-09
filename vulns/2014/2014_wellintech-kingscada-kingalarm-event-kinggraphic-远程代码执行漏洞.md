---
title: WellinTech KingSCADA/KingAlarm&Event/KingGraphic 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: WellinTech KingSCADA KingAlarm Event KingGraphic
published: '2014-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dUkxa1Cb2SFEweW9buAobJEOU5S70xtcD_H78Pe1yVSsKh4pZDxZ65ISRUaIYl3aFG-ofe42XGx-rT3p9dX82Qla35-gA4zDRlTVQ0yuQ9uSsflwxC0ixg20r7p4Cg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-2827
- https://www.tenable.com/plugins/nessus/83774
- https://www.zerodayinitiative.com/advisories/ZDI-14-071/
- https://www.cisa.gov/news-events/ics-advisories/icsa-14-098-02
- https://nvd.nist.gov/vuln/detail/CVE-2014-0787
- https://www.exploit-db.com/exploits/31575
- https://cve.imfht.com/detail/CVE-2013-2827
- https://zone.ci/aliyun/ali_nvd/197078.html
- https://vuldb.com/vuln/66076
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=27344
---

# WellinTech KingSCADA/KingAlarm&Event/KingGraphic 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dUkxa1Cb2SFEweW9buAobJEOU5S70xtcD_H78Pe1yVSsKh4pZDxZ65ISRUaIYl3aFG-ofe42XGx-rT3p9dX82Qla35-gA4zDRlTVQ0yuQ9uSsflwxC0ixg20r7p4Cg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：WellinTech KingSCADA KingAlarm Event KingGraphic
- **收录日期**：2014-01-16
- **PoC 状态**：Not yet public

## 描述

WellinTech KingSCADA、KingAlarm&Event和KingGraphic都是中国亚控（WellinTech）公司的产品。KingSCADA是一套跨平台的SCADA系统软件；KingAlarm&Event是一套数据分析平台；KingGraphic是一套数据展示平台。 WellinTech KingSCADA 3.1及之前的版本，KingAlarm&Event 2.0.2及之前的版本，KingGraphic 3.1及之前的版本中的ActiveX控件存在安全漏洞。远程攻击者可通过设置ProjectURL属性利用该漏洞从远程客户机器上下载任意DLL文件并在目标进程上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-2827
- https://www.tenable.com/plugins/nessus/83774
- https://www.zerodayinitiative.com/advisories/ZDI-14-071/
- https://www.cisa.gov/news-events/ics-advisories/icsa-14-098-02
- https://nvd.nist.gov/vuln/detail/CVE-2014-0787
- https://www.exploit-db.com/exploits/31575
- https://cve.imfht.com/detail/CVE-2013-2827
- https://zone.ci/aliyun/ali_nvd/197078.html
- https://vuldb.com/vuln/66076
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=27344
