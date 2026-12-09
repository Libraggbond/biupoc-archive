---
title: 雅虎通CYFT ft60.dll ActiveX控件GetFile方式任意文件上传漏洞
cve: ''
severity: 严重
type: 路径遍历
vendor: ''
product: 雅虎通CYFT
published: '2007-09-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Jv9kJbxvmV5kZLWGIEshVThdFyLGIFyHY4qWDCh05Y9FzwpYTQufcFBy237jrb1f393nsllwkiBF4OdoRD3VMVRa79fhpfpPmZHZRhupB23P9lohv57YoAK6o8dD739O04G7Lw
references:
- https://www.chinapyg.com/archiver/?tid-22452.html
- https://qkl.seebug.org/vuldb/ssvid-7286
- https://jc.chazidian.com/mip/news173311/
- https://huaidan.org/archives/1605.html
- https://nvd.nist.gov/vuln/detail/CVE-2007-5017
- https://cve.imfht.com/detail/CVE-2007-5017
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=50064
- https://www.cve.org/CVERecord?id=CVE-2007-5017
- https://cn-sec.com/archives/47494.html
- https://qkl.seebug.org/vuldb/ssvid-9044
---

# 雅虎通CYFT ft60.dll ActiveX控件GetFile方式任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Jv9kJbxvmV5kZLWGIEshVThdFyLGIFyHY4qWDCh05Y9FzwpYTQufcFBy237jrb1f393nsllwkiBF4OdoRD3VMVRa79fhpfpPmZHZRhupB23P9lohv57YoAK6o8dD739O04G7Lw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：路径遍历
- **影响产品**：雅虎通CYFT
- **收录日期**：2007-09-21
- **PoC 状态**：Not yet public

## 描述

雅虎通是一款非常流行的即时通讯工具。 雅虎通的CYFT ActiveX控件实现上存在漏洞，远程攻击者可能利用此漏洞向用户系统上传任意文件。 CYFT ActiveX控件的GetFile()方式没有对用户提交的参数做充分的检查过滤，远程攻击者可以通过提供畸形参数向用户系统的任意位置上传任意文件，但是相关的控件默认情况下不能远程调用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.chinapyg.com/archiver/?tid-22452.html
- https://qkl.seebug.org/vuldb/ssvid-7286
- https://jc.chazidian.com/mip/news173311/
- https://huaidan.org/archives/1605.html
- https://nvd.nist.gov/vuln/detail/CVE-2007-5017
- https://cve.imfht.com/detail/CVE-2007-5017
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=50064
- https://www.cve.org/CVERecord?id=CVE-2007-5017
- https://cn-sec.com/archives/47494.html
- https://qkl.seebug.org/vuldb/ssvid-9044
