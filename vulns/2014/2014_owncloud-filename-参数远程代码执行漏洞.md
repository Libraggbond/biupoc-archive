---
title: OwnCloud ‘filename’参数远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: owncloud
product: OwnCloud
published: '2014-10-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hbLpxPrnkso_YUaR6w7D-sMIsePU_AajkbOPoKDOwwEDAdCQ7NYDIueylHJl1nplcNfT_Ao3czFyPt4yFbO_SIDhk16z_7Rbv0yJFkxG4rQ
references:
- https://qkl.seebug.org/vuldb/ssvid-61727
- https://www.exploit-db.com/exploits/32162
- https://nvd.nist.gov/vuln/detail/CVE-2014-2044
- https://www.acunetix.com/vulnerabilities/web/owncloud-improper-control-of-generation-of-code-code-injection-vulnerability-cve-2014-2044/
- https://packetstormsecurity.com/files/125585/ownCloud-4.0.x-4.5.x-Remote-Code-Execution.html
---

# OwnCloud ‘filename’参数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hbLpxPrnkso_YUaR6w7D-sMIsePU_AajkbOPoKDOwwEDAdCQ7NYDIueylHJl1nplcNfT_Ao3czFyPt4yFbO_SIDhk16z_7Rbv0yJFkxG4rQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：OwnCloud
- **收录日期**：2014-10-07
- **PoC 状态**：Not yet public

## 描述

ownCloud是德国ownCloud公司的一套免费且开源的个人云存储解决方案。该方案提供文件管理、音乐存储、日历等功能。 Windows平台下的OwnCloud 4.5.13及之前版本中ajax/upload.php脚本中存在不完整黑名单漏洞。远程攻击者可借助‘filename’参数利用该漏洞绕过既定的访问限制，上传任意名称的文件，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-61727
- https://www.exploit-db.com/exploits/32162
- https://nvd.nist.gov/vuln/detail/CVE-2014-2044
- https://www.acunetix.com/vulnerabilities/web/owncloud-improper-control-of-generation-of-code-code-injection-vulnerability-cve-2014-2044/
- https://packetstormsecurity.com/files/125585/ownCloud-4.0.x-4.5.x-Remote-Code-Execution.html
