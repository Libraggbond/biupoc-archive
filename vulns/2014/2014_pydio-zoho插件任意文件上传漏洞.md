---
title: Pydio Zoho插件任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Pydio
published: '2014-12-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5WHoCqobj2FAND9ypTJqmvNFbTdPkG4Ol5nO0jta5bVsr1SoZGaAC5cBtZoAW_dGPR2G2QTTdekUYHPvXqs5wA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-6227
- https://www.exploit-db.com/exploits/46206
- https://www.cvedetails.com/cve/CVE-2013-6227/
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2013-6227
- https://github.com/advisories/GHSA-c4rc-cjjj-cmgx
- https://www.anquanke.com/post/id/226239
---

# Pydio Zoho插件任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5WHoCqobj2FAND9ypTJqmvNFbTdPkG4Ol5nO0jta5bVsr1SoZGaAC5cBtZoAW_dGPR2G2QTTdekUYHPvXqs5wA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Pydio
- **收录日期**：2014-12-28
- **PoC 状态**：Not yet public

## 描述

Pydio（前称AjaXplorer）是一款基于Web的远程文件管理器。该管理器支持上传和下载文件、在线文件编辑、图片预览等。Zoho是其中的一个插件。 Pydio 5.0.3及之前版本的Zoho插件中的plugins/editor.zoho/agent/save_zoho.php脚本存在任意文件上传漏洞。远程攻击者可通过上传并访问可执行文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-6227
- https://www.exploit-db.com/exploits/46206
- https://www.cvedetails.com/cve/CVE-2013-6227/
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2013-6227
- https://github.com/advisories/GHSA-c4rc-cjjj-cmgx
- https://www.anquanke.com/post/id/226239
