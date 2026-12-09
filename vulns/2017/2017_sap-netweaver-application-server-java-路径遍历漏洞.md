---
title: SAP NetWeaver Application Server Java 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: ''
product: Java
published: '2017-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1FLRD5J1Lpsr3QEJDhrEHhTY_18AQQoNBgBefR1v0Q0VtwGJsXqy65_NbBHM4mcDVzBSllXOMeGu_wWFdqnw9_JmbSA20hMt8koL5ho3YQ
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-27974
- https://www.tenablecloud.cn/plugins/nessus/233477
- https://www.knowsafe.com/ti/info/0/1002572
- https://www.knowsafe.com/ti/info/0/622768
- https://nvd.nist.gov/vuln/detail/CVE-2017-12637
- https://userapps.support.sap.com/sap/support/knowledge/en/3476549
- https://www.sentinelone.com/vulnerability-database/cve-2020-6286/
- https://onapsis.com/blog/active-exploitation-cve-2017-12637-sap/
- https://cve.imfht.com/detail/CVE-2020-6286
- https://stack.chaitin.com/vuldb/detail/6afd849f-c39b-4ee5-bcb4-f465caaaef44
---

# SAP NetWeaver Application Server Java 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1FLRD5J1Lpsr3QEJDhrEHhTY_18AQQoNBgBefR1v0Q0VtwGJsXqy65_NbBHM4mcDVzBSllXOMeGu_wWFdqnw9_JmbSA20hMt8koL5ho3YQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Java
- **收录日期**：2017-08-08
- **PoC 状态**：Not yet public

## 描述

SAP NetWeaver是德国思爱普（SAP）公司的一套面向服务的集成化应用平台，该平台可为SAP应用提供开发和运行环境。SAP NetWeaver Application Server（AS）Java是一款运行于NetWeaver中且基于Java编程语言的应用服务器。 SAP NetWeaver AS Java 7.5版本中的scheduler/ui/js/ffffffffbca41eb4/UIUtilJavaScriptJS目录存在目录遍历漏洞。远程攻击者可借助特制的查询字符串利用该漏洞读取任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2017-27974
- https://www.tenablecloud.cn/plugins/nessus/233477
- https://www.knowsafe.com/ti/info/0/1002572
- https://www.knowsafe.com/ti/info/0/622768
- https://nvd.nist.gov/vuln/detail/CVE-2017-12637
- https://userapps.support.sap.com/sap/support/knowledge/en/3476549
- https://www.sentinelone.com/vulnerability-database/cve-2020-6286/
- https://onapsis.com/blog/active-exploitation-cve-2017-12637-sap/
- https://cve.imfht.com/detail/CVE-2020-6286
- https://stack.chaitin.com/vuldb/detail/6afd849f-c39b-4ee5-bcb4-f465caaaef44
