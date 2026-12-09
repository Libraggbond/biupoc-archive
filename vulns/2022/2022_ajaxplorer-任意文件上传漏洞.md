---
title: AjaXplorer 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: AjaXplorer
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XMHZ95AWszo71plk7SslPLK5WxKcgboGQwVhMncyevl5CQgXTTnaP-JLC10090SpXZb-4HIAHZyHYWPJflI
references:
- https://www.exploit-db.com/exploits/46206
- https://nvd.nist.gov/vuln/detail/CVE-2013-6227
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2013-6227
- https://www.tenable.com/plugins/nessus/70496
- https://pentest-tools.com/vulnerabilities-exploits/ajaxplorer-zoho-plugin-504-directory-traversal-vulnerability_20670
- https://www.cnvd.org.cn/flaw/show/CNVD-2012-6186
- https://avd.aliyun.com/product?prod=ajaxplorer
- https://nvd.nist.gov/vuln/detail/CVE-2013-5688
- https://www.exploit-db.com/exploits/28191
---

# AjaXplorer 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XMHZ95AWszo71plk7SslPLK5WxKcgboGQwVhMncyevl5CQgXTTnaP-JLC10090SpXZb-4HIAHZyHYWPJflI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：AjaXplorer
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

AjaXplorer是一款基于Web的远程文件管理器。该管理器支持上传和下载文件、在线文件编辑、图片预览等。 AjaXplorer 5.0.3之前的版本中存在任意文件上传漏洞，该漏洞源于程序没有充分过滤用户提交的输入。攻击者可利用该漏洞上传任意文件到受影响计算机，导致在受影响应用程序上下文中任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/46206
- https://nvd.nist.gov/vuln/detail/CVE-2013-6227
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2013-6227
- https://www.tenable.com/plugins/nessus/70496
- https://pentest-tools.com/vulnerabilities-exploits/ajaxplorer-zoho-plugin-504-directory-traversal-vulnerability_20670
- https://www.cnvd.org.cn/flaw/show/CNVD-2012-6186
- https://avd.aliyun.com/product?prod=ajaxplorer
- https://nvd.nist.gov/vuln/detail/CVE-2013-5688
- https://www.exploit-db.com/exploits/28191
