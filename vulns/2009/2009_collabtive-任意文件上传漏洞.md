---
title: Collabtive 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Collabtive
published: '2009-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yx6EuZYZybgKqukBzNFNapnXl77P-0MlCnNtF2z3sBE6EN9EBvYr1PFAT7beQuWRdN66dibY4a6xrm66VI4
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6948
- https://www.exploit-db.com/exploits/7076
- https://www.invicti.com/web-application-vulnerabilities/collabtive-unrestricted-upload-of-file-with-dangerous-type-vulnerability-cve-2015-0258
- https://nvd.nist.gov/vuln/detail/CVE-2015-0258
- https://www.exploit-db.com/exploits/38673
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46498
- https://xync.org/2012/06/04/Arbitrary-File-Upload-in-Collabtive.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-10549
- https://www.cnvd.org.cn/patchInfo/show/226801
- https://exchange.xforce.ibmcloud.com/vulnerabilities/76101
---

# Collabtive 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yx6EuZYZybgKqukBzNFNapnXl77P-0MlCnNtF2z3sBE6EN9EBvYr1PFAT7beQuWRdN66dibY4a6xrm66VI4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Collabtive
- **收录日期**：2009-08-12
- **PoC 状态**：Not yet public

## 描述

Collabtive 0.4.8中存在任意文件上传漏洞。远程认证用户可以借助上传一个具有可执行扩展名的一个文件并运用text/plain MIME形式，然后向files/的文件提交一个直接请求来访问该文件，以执行任意代码。该文件与(1) managefile.php中的showproject操作 或 (2) Messages 部件有关。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6948
- https://www.exploit-db.com/exploits/7076
- https://www.invicti.com/web-application-vulnerabilities/collabtive-unrestricted-upload-of-file-with-dangerous-type-vulnerability-cve-2015-0258
- https://nvd.nist.gov/vuln/detail/CVE-2015-0258
- https://www.exploit-db.com/exploits/38673
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46498
- https://xync.org/2012/06/04/Arbitrary-File-Upload-in-Collabtive.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-10549
- https://www.cnvd.org.cn/patchInfo/show/226801
- https://exchange.xforce.ibmcloud.com/vulnerabilities/76101
