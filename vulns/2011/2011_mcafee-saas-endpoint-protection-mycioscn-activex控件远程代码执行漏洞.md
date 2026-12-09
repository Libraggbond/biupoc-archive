---
title: McAfee SaaS Endpoint Protection myCIOScn ActiveX控件远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: McAfee SaaS Endpoint Protection
published: '2011-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RfSQDo5KlL_S8SArwuN5rJPdX0A7yuJ0HosUUq-ifIa16Gd9GsIHBbikg8ozuUU3A1ycG3A9AiLX-KniuELLx71BZm12usqpsFl5i42cvjWZP4UkXC-RpqlQW_L9SdLiz8U7oV43oQ
references:
- https://www.nsfocus.net/vulndb/17459
- https://exchange.xforce.ibmcloud.com/vulnerabilities/69093
- https://www.nsfocus.net/vulndb/18474
- https://www.cve.org/CVERecord?id=CVE-2011-3007
- https://www.zerodayinitiative.com/advisories/ZDI-12-012/
- https://www.tenable.com/plugins/nessus/57713
- https://www.rapid7.com/db/modules/exploit/windows/fileformat/mcafee_showreport_exec/
- https://seclists.org/fulldisclosure/2012/Jan/180
- https://www.technewsworld.com/story/mcafee-supplies-antidote-for-tainted-saas-security-74242.html
- https://www.cisa.gov/news-events/bulletins/sb11-228
---

# McAfee SaaS Endpoint Protection myCIOScn ActiveX控件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RfSQDo5KlL_S8SArwuN5rJPdX0A7yuJ0HosUUq-ifIa16Gd9GsIHBbikg8ozuUU3A1ycG3A9AiLX-KniuELLx71BZm12usqpsFl5i42cvjWZP4UkXC-RpqlQW_L9SdLiz8U7oV43oQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：McAfee SaaS Endpoint Protection
- **收录日期**：2011-08-11
- **PoC 状态**：Not yet public

## 描述

McAfee SaaS Endpoint Protection Suite之前名为Total Protection Service，可有效防护病毒、间谍软件、Web威胁和黑客攻击。 McAfee SaaS Endpoint Protection 5.2.1版本和之前版本的myCIOScn ActiveX控件(myCIOScn.dll)中存在漏洞。通过ActiveX公开的MyCioScan.Scan.ReportFile参数可设置为包含敏感系统文件和目录的任意文件名。远程攻击者可通过指定MyCioScan.Scan.ReportFile参数中的任意文件名写入任意文件，借助MyCioScan.Scan.Start()方法中的特制参数，将脚本结构注入到AV扫描结尾处的日志文件中，导致执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/17459
- https://exchange.xforce.ibmcloud.com/vulnerabilities/69093
- https://www.nsfocus.net/vulndb/18474
- https://www.cve.org/CVERecord?id=CVE-2011-3007
- https://www.zerodayinitiative.com/advisories/ZDI-12-012/
- https://www.tenable.com/plugins/nessus/57713
- https://www.rapid7.com/db/modules/exploit/windows/fileformat/mcafee_showreport_exec/
- https://seclists.org/fulldisclosure/2012/Jan/180
- https://www.technewsworld.com/story/mcafee-supplies-antidote-for-tainted-saas-security-74242.html
- https://www.cisa.gov/news-events/bulletins/sb11-228
