---
title: IBM Cognos Express硬编码凭据绕过安全限制漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Express
published: '2010-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fNMfy3Z79kkILQYw5Tq3q1b7dN73XPZkPaA2SFoZ0q-LC4S90gw7R5uKZAH0kskyn5S3ozp6zhnackgPVmUYwZPO_OpA-G5n5jbwp3Wq66WjQD7N
references:
- https://nvd.nist.gov/vuln/detail/CVE-2010-0557
- https://vuldb.com/vuln/51767
- https://www.cnvd.org.cn/patchInfo/show/2351
- https://my.saintcorporation.com/cgi-bin/exploit_info/ibm_cognos_express_backdoor_account
- http://www-01.ibm.com/support/docview.wss?uid=swg21426057
- https://www.threatquarters.com/cves/CVE-2010-0557
- https://vulners.com/cve/CVE-2010-0557
---

# IBM Cognos Express硬编码凭据绕过安全限制漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fNMfy3Z79kkILQYw5Tq3q1b7dN73XPZkPaA2SFoZ0q-LC4S90gw7R5uKZAH0kskyn5S3ozp6zhnackgPVmUYwZPO_OpA-G5n5jbwp3Wq66WjQD7N) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Express
- **收录日期**：2010-02-06
- **PoC 状态**：Not yet public

## 描述

IBM Cognos Express是美国IBM公司的一套为满足中型企业的需求而构建的集成商业智能（BI）和计划解决方案。该方案提供报表、分析、仪表盘、记分卡、规划、预算和预测等功能。 IBM Cognos Express中的Tomcat Manager组件使用了硬编码的凭据，远程用户可以通过这个凭据获得对组件的非授权访问并执行拒绝服务攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2010-0557
- https://vuldb.com/vuln/51767
- https://www.cnvd.org.cn/patchInfo/show/2351
- https://my.saintcorporation.com/cgi-bin/exploit_info/ibm_cognos_express_backdoor_account
- http://www-01.ibm.com/support/docview.wss?uid=swg21426057
- https://www.threatquarters.com/cves/CVE-2010-0557
- https://vulners.com/cve/CVE-2010-0557
