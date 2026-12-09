---
title: Cisco Unified IP 9900 phones 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: cisco
product: Cisco Unified IP 9900 phones
published: '2015-02-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FSa0fM78_7rk6vNAdi7hTBfrkpLUTYuFxc2et8rrzmvpKJZXkLTPRLm8Esrbks3SMGxDmkcJngesFI2ghPtGNbw_SN_6H4MykWojcaoc38g
references:
- https://www.cisco.com/c/en/us/support/docs/csa/Cisco-SA-20150204-CVE-2015-0604.html
- https://sec.cloudapps.cisco.com/security/center/contentxml/CiscoSecurityAdvisory/Cisco-SA-20150204-CVE-2015-0604/cvrf/Cisco-SA-20150204-CVE-2015-0604_cvrf.xml
- https://cve.scap.org.cn/vulnerabilities/vendor/cisco?page=230
- https://www.voipinfo.net/docs/cisco/Cisco%20Unified%20IP%20Phone%208900%209900%20Series%20Insecure%20File%20Permissions%20Vulnerability.pdf
- https://vulmon.com/searchpage?q=cisco%20unified%20ip%20phones%209900%20series%20firmware%20-&sortby=byriskscore&scoretype=cvssv3
- https://www.cve.org/Resources/Media/Archives/OldWebsite/data/refs/refmap/source-CISCO.html
- https://bst.cisco.com/quickview/bug/CSCup92790
---

# Cisco Unified IP 9900 phones 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FSa0fM78_7rk6vNAdi7hTBfrkpLUTYuFxc2et8rrzmvpKJZXkLTPRLm8Esrbks3SMGxDmkcJngesFI2ghPtGNbw_SN_6H4MykWojcaoc38g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Cisco Unified IP 9900 phones
- **收录日期**：2015-02-07
- **PoC 状态**：Not yet public

## 描述

Cisco Unified IP 9900 phones是美国思科（Cisco）公司的9900系列IP电话终端设备。该设备提供语音、视频等功能。 使用9.4(.1)及之前版本固件的Cisco Unified IP 9900 phones的Web框架中存在安全漏洞。远程攻击者可通过发送特制的HTTP请求利用该漏洞向文件系统的任意位置上传文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisco.com/c/en/us/support/docs/csa/Cisco-SA-20150204-CVE-2015-0604.html
- https://sec.cloudapps.cisco.com/security/center/contentxml/CiscoSecurityAdvisory/Cisco-SA-20150204-CVE-2015-0604/cvrf/Cisco-SA-20150204-CVE-2015-0604_cvrf.xml
- https://cve.scap.org.cn/vulnerabilities/vendor/cisco?page=230
- https://www.voipinfo.net/docs/cisco/Cisco%20Unified%20IP%20Phone%208900%209900%20Series%20Insecure%20File%20Permissions%20Vulnerability.pdf
- https://vulmon.com/searchpage?q=cisco%20unified%20ip%20phones%209900%20series%20firmware%20-&sortby=byriskscore&scoretype=cvssv3
- https://www.cve.org/Resources/Media/Archives/OldWebsite/data/refs/refmap/source-CISCO.html
- https://bst.cisco.com/quickview/bug/CSCup92790
