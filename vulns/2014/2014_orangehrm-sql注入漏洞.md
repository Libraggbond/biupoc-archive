---
title: OrangeHRM SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: OrangeHRM
published: '2014-09-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ATdG_CE-5hntEqIp8ozpOAfxGovyDf9wByCYmQAhXPqu41n2MAfkd21B6eVCw4v_6Fw
references:
- https://horizon3.ai/attack-research/disclosures/cve-2020-29437-authenticated-sql-injection-in-orangehrm-4-6-0-1/
- https://www.vicarius.io/vsociety/posts/authenticated-sqli-in-orangehrm-cve-2020-29437
- https://app.opencve.io/cve/?vendor=orangehrm
- https://www.exploit-db.com/exploits/38011
- https://www.immuniweb.com/advisory/HTB23057
- https://seclists.org/bugtraq/2012/Nov/28
- https://nvd.nist.gov/vuln/detail/CVE-2020-29437
- https://vuldb.com/vuln/266375
- https://nvd.nist.gov/vuln/detail/CVE-2012-5367
- https://www.immuniweb.com/advisory/HTB23119
- https://www.exploit-db.com/exploits/37142
- https://avd.aliyun.com/detail?id=AVD-2020-29437
- https://www.linuxidc.com/Linux/2012-11/73884.htm
- https://qkl.seebug.org/vuldb/ssvid-24280
- https://vulners.com/htbridge/HTB23119
- https://nvd.nist.gov/vuln/detail/CVE-2012-1506
- https://github.com/orangehrm/orangehrm/security
- https://github.com/advisories/GHSA-m5vh-g3xf-grvj
- https://github.com/advisories/GHSA-h44f-xp3m-jxrx
- https://github.com/adysec/POC/blob/main/wpoc/OrangeHRM/OrangeHRM-viewProjects%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CVE-2024-36428).md
- https://github.com/eeeeeeeeee-code/POC
- https://github.com/dontian122/POC
- https://github.com/k3ppf0r/2024-PocLib
- https://github.com/zeroChen00/exp-poc
- https://github.com/zjr-g/wy876_POC
---

# OrangeHRM SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ATdG_CE-5hntEqIp8ozpOAfxGovyDf9wByCYmQAhXPqu41n2MAfkd21B6eVCw4v_6Fw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：OrangeHRM
- **收录日期**：2014-09-17
- **PoC 状态**：Not yet public

## 描述

OrangeHRM是美国OrangeHRM公司的一套全面的人力资源管理系统（HRM）。该系统支持雇员资料管理、员工自服务、考勤等。 OrangeHRM 2.7之前版本的lib/models/benefits/Hsp.php脚本的‘updateStatus’函数中存在SQL注入漏洞，该漏洞源于plugins/ajaxCalls/haltResumeHsp.php脚本没有充分过滤‘hspSummaryId’参数。远程攻击者可利用该漏洞执行任意SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://horizon3.ai/attack-research/disclosures/cve-2020-29437-authenticated-sql-injection-in-orangehrm-4-6-0-1/
- https://www.vicarius.io/vsociety/posts/authenticated-sqli-in-orangehrm-cve-2020-29437
- https://app.opencve.io/cve/?vendor=orangehrm
- https://www.exploit-db.com/exploits/38011
- https://www.immuniweb.com/advisory/HTB23057
- https://seclists.org/bugtraq/2012/Nov/28
- https://nvd.nist.gov/vuln/detail/CVE-2020-29437
- https://vuldb.com/vuln/266375
- https://nvd.nist.gov/vuln/detail/CVE-2012-5367
- https://www.immuniweb.com/advisory/HTB23119
- https://www.exploit-db.com/exploits/37142
- https://avd.aliyun.com/detail?id=AVD-2020-29437
- https://www.linuxidc.com/Linux/2012-11/73884.htm
- https://qkl.seebug.org/vuldb/ssvid-24280
- https://vulners.com/htbridge/HTB23119
- https://nvd.nist.gov/vuln/detail/CVE-2012-1506
- https://github.com/orangehrm/orangehrm/security
- https://github.com/advisories/GHSA-m5vh-g3xf-grvj
- https://github.com/advisories/GHSA-h44f-xp3m-jxrx
- https://github.com/adysec/POC/blob/main/wpoc/OrangeHRM/OrangeHRM-viewProjects%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CVE-2024-36428).md
- https://github.com/eeeeeeeeee-code/POC
- https://github.com/dontian122/POC
- https://github.com/k3ppf0r/2024-PocLib
- https://github.com/zeroChen00/exp-poc
- https://github.com/zjr-g/wy876_POC
