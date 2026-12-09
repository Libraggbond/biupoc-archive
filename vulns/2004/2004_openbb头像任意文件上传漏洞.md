---
title: OpenBB头像任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: OpenBB
published: '2004-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gpTCvUFdV8ZgjmDTlKbg5AULMG4BFVihn-NkG5gYDNiTEvaH_rtCfXgoRoVYcqsirNk-95XAedvIAwazbvje
references:
- https://cve.imfht.com/detail/CVE-2004-1969
- https://exchange.xforce.ibmcloud.com/vulnerabilities/15971
- https://marc.info/?l=bugtraq&m=108301983206107&w=2
- https://github.com/advisories/GHSA-h7fr-v3cv-9v29
---

# OpenBB头像任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gpTCvUFdV8ZgjmDTlKbg5AULMG4BFVihn-NkG5gYDNiTEvaH_rtCfXgoRoVYcqsirNk-95XAedvIAwazbvje) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：OpenBB
- **收录日期**：2004-04-25
- **PoC 状态**：Not yet public

## 描述

Open Bulletin Board (OpenBB) 1.0.6及其早期版本中的头像上传功能存在漏洞。远程攻击者可以通过上传收录了诸如Javascript代码的脚本文件来执行任意脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2004-1969
- https://exchange.xforce.ibmcloud.com/vulnerabilities/15971
- https://marc.info/?l=bugtraq&m=108301983206107&w=2
- https://github.com/advisories/GHSA-h7fr-v3cv-9v29
