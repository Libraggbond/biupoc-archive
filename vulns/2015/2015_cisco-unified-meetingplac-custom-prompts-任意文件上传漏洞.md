---
title: Cisco Unified MeetingPlac Custom Prompts 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: cisco
product: Cisco Unified MeetingPlac
published: '2015-04-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uGEH4jIBu3gKhjIfEy4kHbAHwISfWbTlrTjos9oNqCAcy3KjpegS3wzNnDCoHLxuNRvHv5bNmARKdyT929BGD5H3neQIvgHCiB6uBI_lWCUMjdZvol1XIOIFeZ4
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2015-02660
- https://nvd.nist.gov/vuln/detail/CVE-2015-0702
- https://www.cisco.com/c/en/us/support/docs/csa/Cisco-SA-20150420-CVE-2015-0702.html
- https://cve.scap.org.cn/vulnerability/VHN-74335
- https://vulnerability.circl.lu/vuln/cnvd-2015-02660
- https://cve.imfht.com/detail/CVE-2015-0702
- https://avd.aliyun.com/product?prod=unified_meetingplace&page=0
- https://cxsecurity.com/cveproduct/26/10064/unified_meetingplace/
- https://strobes.co/vi/cve/CVE-2015-0702/
---

# Cisco Unified MeetingPlac Custom Prompts 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uGEH4jIBu3gKhjIfEy4kHbAHwISfWbTlrTjos9oNqCAcy3KjpegS3wzNnDCoHLxuNRvHv5bNmARKdyT929BGD5H3neQIvgHCiB6uBI_lWCUMjdZvol1XIOIFeZ4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Cisco Unified MeetingPlac
- **收录日期**：2015-04-21
- **PoC 状态**：Not yet public

## 描述

Cisco Unified MeetingPlace是美国思科（Cisco）公司的一套多媒体会议解决方案。该方案提供了将语音、视频和Web会议集成在一起的用户环境。 Cisco Unified MeetingPlace 8.6(1.9)版本的Custom Prompts上传实现过程中存在任意文件上传漏洞。远程攻击者可通过使用‘languageShortName’参数上传特制的文件（提供shell访问）利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2015-02660
- https://nvd.nist.gov/vuln/detail/CVE-2015-0702
- https://www.cisco.com/c/en/us/support/docs/csa/Cisco-SA-20150420-CVE-2015-0702.html
- https://cve.scap.org.cn/vulnerability/VHN-74335
- https://vulnerability.circl.lu/vuln/cnvd-2015-02660
- https://cve.imfht.com/detail/CVE-2015-0702
- https://avd.aliyun.com/product?prod=unified_meetingplace&page=0
- https://cxsecurity.com/cveproduct/26/10064/unified_meetingplace/
- https://strobes.co/vi/cve/CVE-2015-0702/
