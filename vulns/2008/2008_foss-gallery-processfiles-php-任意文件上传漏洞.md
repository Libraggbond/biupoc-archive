---
title: FOSS Gallery 'processFiles.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: FOSS Gallery
published: '2008-10-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lJt6zPchxzTsSD8ZnpAazmdJYvfsVtmKBCYzsYTvRJxOTruMi5uTIdOOVKmkixX7pi_m5oSI-Aqww1SZlO-sjch3g71jnWxF4Gsp1Re_xeo1xRs
references:
- https://www.exploit-db.com/exploits/6680
- https://nvd.nist.gov/vuln/detail/CVE-2008-4509
- https://www.exploit-db.com/exploits/6670
- https://www.exploit-db.com/exploits/6674
- https://cxsecurity.com/cveproduct/13981/foss_gallery/
- https://vulnerability.circl.lu/vuln/CVE-2008-4509
- https://cxsecurity.com/cveshow/CVE-2008-4509/
---

# FOSS Gallery 'processFiles.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lJt6zPchxzTsSD8ZnpAazmdJYvfsVtmKBCYzsYTvRJxOTruMi5uTIdOOVKmkixX7pi_m5oSI-Aqww1SZlO-sjch3g71jnWxF4Gsp1Re_xeo1xRs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：FOSS Gallery
- **收录日期**：2008-10-10
- **PoC 状态**：Not yet public

## 描述

FOSS Gallery Admin 和 FOSS Gallery Public的processFiles.php中存在无限制文件上传漏洞，远程攻击者可以通过上传一个具有可执行扩展名的文件并通过向根目录下的文件提出一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/6680
- https://nvd.nist.gov/vuln/detail/CVE-2008-4509
- https://www.exploit-db.com/exploits/6670
- https://www.exploit-db.com/exploits/6674
- https://cxsecurity.com/cveproduct/13981/foss_gallery/
- https://vulnerability.circl.lu/vuln/CVE-2008-4509
- https://cxsecurity.com/cveshow/CVE-2008-4509/
