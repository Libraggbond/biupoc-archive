---
title: Lomtec ActiveWeb Professional EasyEdit模块任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Lomtec ActiveWeb Professional
published: '2011-01-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/omzraJu4G0ipj89qsDNKQqcmsZrb4uVOztw5b6TgDBPfcBqLAr7GsmqNQx1zj9_Lyo2zIvVCcpIdwWm6aP5VqQEuqlfmIfcjlJM0Xk7mKdvRElg8PTXIPNfIdHUKRiY
references:
- https://nvd.nist.gov/vuln/detail/CVE-2011-0678
- https://www.exploit-db.com/exploits/35256
- https://www.cvedetails.com/cve/CVE-2011-0678/
- https://www.kb.cert.org/vuls/id/528212
- http://202.112.51.190:8080/vuln/VHN-48623
- https://cve.imfht.com/detail/CVE-2011-0678
- https://jvn.jp/vu/JVNVU528212/index.html
- https://cxsecurity.com/issue/WLB-2011010102
- https://exchange.xforce.ibmcloud.com/vulnerabilities/65013
---

# Lomtec ActiveWeb Professional EasyEdit模块任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/omzraJu4G0ipj89qsDNKQqcmsZrb4uVOztw5b6TgDBPfcBqLAr7GsmqNQx1zj9_Lyo2zIvVCcpIdwWm6aP5VqQEuqlfmIfcjlJM0Xk7mKdvRElg8PTXIPNfIdHUKRiY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Lomtec ActiveWeb Professional
- **收录日期**：2011-01-29
- **PoC 状态**：Not yet public

## 描述

Lomtec ActiveWeb Professional 是一款全功能的WEB内容管理系统。 Lomtec ActiveWeb Professional 3.0版本中的EasyEdit模块中存在无限制文件上传漏洞。远程攻击者可以借助EasyEdit.cfm的getImagefile组件中的UploadDirectory和Accepted Extensions字段，通过上传可执行文件的方式执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2011-0678
- https://www.exploit-db.com/exploits/35256
- https://www.cvedetails.com/cve/CVE-2011-0678/
- https://www.kb.cert.org/vuls/id/528212
- http://202.112.51.190:8080/vuln/VHN-48623
- https://cve.imfht.com/detail/CVE-2011-0678
- https://jvn.jp/vu/JVNVU528212/index.html
- https://cxsecurity.com/issue/WLB-2011010102
- https://exchange.xforce.ibmcloud.com/vulnerabilities/65013
