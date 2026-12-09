---
title: AlstraSoft SendIt Pro 脚本submit_file.php 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: AlstraSoft SendIt Pro
published: '2009-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WSpL8pycCUiWiILKBCk_GPOz9Ycy2zGZdFvFMoWS4h7Uvj_HLWNyewNPMeGhZYEfvk8n--LuutbXNduMUtjcqUCpaucBL2oh_zD3X5DJXqElJa0ZJu6anlWcq-s_Jz0
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6932
- https://www.exploit-db.com/exploits/7101
- https://vuldb.com/vuln/49357
- https://cve.imfht.com/detail/CVE-2008-6932
- https://vuldb.com/zh/?id.49357
- https://www.threatquarters.com/cves/CVE-2008-6932
- https://vulmon.com/searchpage?q=Alstrasoft%20Sendit&scoretype=epss
---

# AlstraSoft SendIt Pro 脚本submit_file.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WSpL8pycCUiWiILKBCk_GPOz9Ycy2zGZdFvFMoWS4h7Uvj_HLWNyewNPMeGhZYEfvk8n--LuutbXNduMUtjcqUCpaucBL2oh_zD3X5DJXqElJa0ZJu6anlWcq-s_Jz0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：AlstraSoft SendIt Pro
- **收录日期**：2009-08-12
- **PoC 状态**：Not yet public

## 描述

AlstraSoft SendIt Pro的submit_file.php中的中的任意文件上传漏洞。远程认证用户可以通过上传一个具有可执行扩展名的一个文件并向send/files/的文件提交一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6932
- https://www.exploit-db.com/exploits/7101
- https://vuldb.com/vuln/49357
- https://cve.imfht.com/detail/CVE-2008-6932
- https://vuldb.com/zh/?id.49357
- https://www.threatquarters.com/cves/CVE-2008-6932
- https://vulmon.com/searchpage?q=Alstrasoft%20Sendit&scoretype=epss
