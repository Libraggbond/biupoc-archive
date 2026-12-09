---
title: MediaWiki 任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: mediawiki
product: MediaWiki
published: '2013-11-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Leozfs1aBcMvucqAyM0_ATHv5g2arwGMPe4En-O8GbhV9eyy8e1I9vkDQChL7IZ4hvZoYdNtPYyjdLqwVA
references:
- https://vulners.com/seebug/SSV:60817
- https://www.tenablecloud.cn/plugins/nessus/66841
- https://www.netentsec.com/support/show-loopholeupgrade-4287.html
- http://www.linuxidc.com/Linux/2015-11/125010.htm
- https://qkl.seebug.org/appdir/MediaWiki
- https://nvd.nist.gov/vuln/detail/CVE-2013-2114
- https://security.snyk.io/vuln/SNYK-PHP-MEDIAWIKICORE-5848037
- https://www.cve.org/CVERecord?id=CVE-2013-2114
- https://nvd.nist.gov/vuln/detail/CVE-2014-1610
- https://blog.qualys.com/vulnerabilities-threat-research/2014/02/27/mediawiki-djvu-and-pdf-file-upload-remote-code-execution-vulnerability-cve-2014-1610
- https://www.cvedetails.com/cve/CVE-2015-8003/
- https://github.com/advisories/GHSA-4pqg-hr8r-h5cw
---

# MediaWiki 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Leozfs1aBcMvucqAyM0_ATHv5g2arwGMPe4En-O8GbhV9eyy8e1I9vkDQChL7IZ4hvZoYdNtPYyjdLqwVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：MediaWiki
- **收录日期**：2013-11-18
- **PoC 状态**：Not yet public

## 描述

MediaWiki是美国维基媒体（Wikimedia）基金会和MediaWiki志愿者共同开发维护的一套自由免费的基于网络的Wiki引擎，它可用于部署内部的知识管理和内容管理系统。 MediaWiki 1.19至1.19.6版本和1.20.6之前的1.20.x版本中的chunk upload API中存在未限制文件上传漏洞。远程攻击者可通过上传可执行的扩展文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vulners.com/seebug/SSV:60817
- https://www.tenablecloud.cn/plugins/nessus/66841
- https://www.netentsec.com/support/show-loopholeupgrade-4287.html
- http://www.linuxidc.com/Linux/2015-11/125010.htm
- https://qkl.seebug.org/appdir/MediaWiki
- https://nvd.nist.gov/vuln/detail/CVE-2013-2114
- https://security.snyk.io/vuln/SNYK-PHP-MEDIAWIKICORE-5848037
- https://www.cve.org/CVERecord?id=CVE-2013-2114
- https://nvd.nist.gov/vuln/detail/CVE-2014-1610
- https://blog.qualys.com/vulnerabilities-threat-research/2014/02/27/mediawiki-djvu-and-pdf-file-upload-remote-code-execution-vulnerability-cve-2014-1610
- https://www.cvedetails.com/cve/CVE-2015-8003/
- https://github.com/advisories/GHSA-4pqg-hr8r-h5cw
