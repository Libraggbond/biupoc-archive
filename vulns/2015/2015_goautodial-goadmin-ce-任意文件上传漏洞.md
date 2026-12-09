---
title: GoAutoDial GoAdmin CE 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: GoAutoDial GoAdmin CE
published: '2015-05-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W463Rh5icc8T4wmiycygZty6mEqRf3DJcgoAFadPcITUX_f-FC-7Lrqpx8oCdky-p2a52r0lP4cIppKTGNwxws-zj1t3E-cW7g
references:
- https://nvd.nist.gov/vuln/detail/CVE-2015-2842
- https://avd.aliyun.com/detail?id=AVD-2015-2842
- https://www.exploit-db.com/exploits/36807
- https://www.cnvd.org.cn/flaw/flawListByManu/69201
- https://vuldb.com/vuln/75240
- https://nvd.nist.gov/vuln/detail/CVE-2015-2844
- https://www.cvedetails.com/cve/CVE-2015-2842/
- https://github.com/advisories/GHSA-44R7-8Q32-6CXX
- https://www.threatquarters.com/cves/CVE-2015-2842
- https://cvepremium.circl.lu/vuln/cve-2015-2845
---

# GoAutoDial GoAdmin CE 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W463Rh5icc8T4wmiycygZty6mEqRf3DJcgoAFadPcITUX_f-FC-7Lrqpx8oCdky-p2a52r0lP4cIppKTGNwxws-zj1t3E-cW7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：GoAutoDial GoAdmin CE
- **收录日期**：2015-05-13
- **PoC 状态**：Not yet public

## 描述

GoAutoDial是菲律宾GoAutoDial公司的一套开源的基于Web运行于CentOS系统中的呼叫中心软件。GoAdmin CE是其中的一套管理员应用程序。 GoAutoDial GoAdmin CE 3.3-1421902800之前3.x版本的audiostore上传功能中的go_audiostore.php脚本存在任意文件上传漏洞。远程攻击者可通过上传可执行文件，并发送直接的请求访问该文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2015-2842
- https://avd.aliyun.com/detail?id=AVD-2015-2842
- https://www.exploit-db.com/exploits/36807
- https://www.cnvd.org.cn/flaw/flawListByManu/69201
- https://vuldb.com/vuln/75240
- https://nvd.nist.gov/vuln/detail/CVE-2015-2844
- https://www.cvedetails.com/cve/CVE-2015-2842/
- https://github.com/advisories/GHSA-44R7-8Q32-6CXX
- https://www.threatquarters.com/cves/CVE-2015-2842
- https://cvepremium.circl.lu/vuln/cve-2015-2845
