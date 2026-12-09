---
title: Symantec Web Gateway任意文件上传漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Symantec Web Gateway
published: '2012-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/49CIxJWhGs3aXSbwZybM4Y2vLH3kQjqN3l0xmJIAL_HXhrmk6si8DTSfgakJFf4j8x-Yc1DoW8fnfkbB0AKU3PPPVPwFkqk
references:
- https://cve.imfht.com/intel/492165
- https://www.cnvd.org.cn/flaw/show/CNVD-2018-10130
- https://www.tenablecloud.cn/plugins/nessus/59209
- https://avd.aliyun.com/detail?id=AVD-2012-0299
- https://www.rapid7.com/db/modules/exploit/linux/http/symantec_web_gateway_file_upload/
- https://www.cvedetails.com/cve/CVE-2016-10258/
- https://www.exploit-db.com/exploits/47392
- https://www.tenable.com/plugins/nessus/59209
- https://cve.imfht.com/analysis-public/CVE-2012-0299
- https://www.nsfocus.net/vulndb/19662
---

# Symantec Web Gateway任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/49CIxJWhGs3aXSbwZybM4Y2vLH3kQjqN3l0xmJIAL_HXhrmk6si8DTSfgakJFf4j8x-Yc1DoW8fnfkbB0AKU3PPPVPwFkqk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Symantec Web Gateway
- **收录日期**：2012-05-22
- **PoC 状态**：Not yet public

## 描述

Symantec Web Gateway（SWG）是美国赛门铁克（Symantec）公司的一套网络内容过滤软件。该软件提供网络内容过滤、数据泄露防护等功能。 Symantec Web Gateway 5.0.3之前版本中存在任意文件上传漏洞。攻击者可利用该漏洞在web服务器进程上下文中上传任意代码并运行它，这可能有助于未授权访问或者以提升的权限执行操作系统命令，也可能执行其他的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/intel/492165
- https://www.cnvd.org.cn/flaw/show/CNVD-2018-10130
- https://www.tenablecloud.cn/plugins/nessus/59209
- https://avd.aliyun.com/detail?id=AVD-2012-0299
- https://www.rapid7.com/db/modules/exploit/linux/http/symantec_web_gateway_file_upload/
- https://www.cvedetails.com/cve/CVE-2016-10258/
- https://www.exploit-db.com/exploits/47392
- https://www.tenable.com/plugins/nessus/59209
- https://cve.imfht.com/analysis-public/CVE-2012-0299
- https://www.nsfocus.net/vulndb/19662
