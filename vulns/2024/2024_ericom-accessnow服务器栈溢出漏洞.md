---
title: Ericom AccessNow服务器栈溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: ''
product: Ericom AccessNow
published: '2024-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qqQA6ryiHXyP9UNRM4irAS8_udOWM9Kcsk4j8E5L5QoR8sI3WFIcPbkIUfNefBO3ypcggrn6Zzal2Ufkm4ucpd54Yw
references:
- https://www.tenablecloud.cn/plugins/nessus/76311
- https://www.tenable.com/plugins/nessus/76311
- https://zh-tw.tenable.com/plugins/nessus/76311
- https://nvd.nist.gov/vuln/detail/CVE-2014-3913
- https://www.zerodayinitiative.com/advisories/ZDI-14-160/
- https://sc.ericom.com/security-erm-2014-610.asp
- https://www.exploit-db.com/exploits/33817
- https://www.rapid7.com/db/modules/exploit/windows/http/ericom_access_now_bof/
- https://app.opencve.io/cve/?vendor=ericom&product=accessnow_server
- https://www.nsfocus.net/vulndb/28636
---

# Ericom AccessNow服务器栈溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qqQA6ryiHXyP9UNRM4irAS8_udOWM9Kcsk4j8E5L5QoR8sI3WFIcPbkIUfNefBO3ypcggrn6Zzal2Ufkm4ucpd54Yw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：Ericom AccessNow
- **收录日期**：2024-06-13
- **PoC 状态**：Not yet public

## 描述

Ericom AccessNow服务器中存在栈溢出漏洞。该漏洞是由于对访问不存在文件的HTTP请求处理不当引起的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/nessus/76311
- https://www.tenable.com/plugins/nessus/76311
- https://zh-tw.tenable.com/plugins/nessus/76311
- https://nvd.nist.gov/vuln/detail/CVE-2014-3913
- https://www.zerodayinitiative.com/advisories/ZDI-14-160/
- https://sc.ericom.com/security-erm-2014-610.asp
- https://www.exploit-db.com/exploits/33817
- https://www.rapid7.com/db/modules/exploit/windows/http/ericom_access_now_bof/
- https://app.opencve.io/cve/?vendor=ericom&product=accessnow_server
- https://www.nsfocus.net/vulndb/28636
