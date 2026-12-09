---
title: Apple OS X Bluetooth组件远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: apple
product: Apple OS X
published: '2016-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eAXt-x7X6cUgRvz_vfSWpM9JF9WsdOuN716tldYssdZhsDJg1uF85ccQJplXYIrDjvia4o4WGvgUGpDpRyoOepSshbSam3M2ukMZtRU
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-01873
- https://avd.aliyun.com/detail?id=AVD-2017-2420
- http://202.112.51.190:8080/vulns/3?related=VHN-83294
- https://www.cvedetails.com/cve/CVE-2014-4390/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/96052
- https://cve.imfht.com/detail/CVE-2015-3787
- https://www.variotdbs.pl/vuln/VAR-201603-0146/
- https://cve.imfht.com/detail/CVE-2016-4703?lang=en
- https://www.hkcert.org/tc/security-bulletin/apple-os-x-multiple-vulnerabilities-5
---

# Apple OS X Bluetooth组件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eAXt-x7X6cUgRvz_vfSWpM9JF9WsdOuN716tldYssdZhsDJg1uF85ccQJplXYIrDjvia4o4WGvgUGpDpRyoOepSshbSam3M2ukMZtRU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Apple OS X
- **收录日期**：2016-03-24
- **PoC 状态**：Not yet public

## 描述

Apple OS X是美国苹果（Apple）公司为Mac计算机所开发的一套专用操作系统。Bluetooth是其中的一个蓝牙组件。 Apple OS X 10.11.4之前版本的Bluetooth组件中存在安全漏洞。Apple OS X 10.11.4之前版本的Bluetooth中存在安全漏洞。攻击者可借助特制的应用程序利用该漏洞以内核权限执行任意代码或造成拒绝服务（内存损坏）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2016-01873
- https://avd.aliyun.com/detail?id=AVD-2017-2420
- http://202.112.51.190:8080/vulns/3?related=VHN-83294
- https://www.cvedetails.com/cve/CVE-2014-4390/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/96052
- https://cve.imfht.com/detail/CVE-2015-3787
- https://www.variotdbs.pl/vuln/VAR-201603-0146/
- https://cve.imfht.com/detail/CVE-2016-4703?lang=en
- https://www.hkcert.org/tc/security-bulletin/apple-os-x-multiple-vulnerabilities-5
