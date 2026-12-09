---
title: EncapsGallery core/misc.class.php 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: EncapsGallery
published: '2008-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zB9XNadPFWVotkb4xOUcD59Q0Ixvq_Q7OBcZAP4iC9nDGr0BlyeMykLdWoCJNtZqe5RaikQN3tbX_fmisZfSpw0ntTGRyERxBK7chNQnlsAu7-axJA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-1988
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2008-1988
- https://avd.aquasec.com/nvd/2008/cve-2008-1988/
- https://strobes.co/vi/cve/CVE-2008-1988
- https://exchange.xforce.ibmcloud.com/vulnerabilities/41949
- http://www.securityfocus.com/bid/28887
- http://secunia.com/advisories/29824
---

# EncapsGallery core/misc.class.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zB9XNadPFWVotkb4xOUcD59Q0Ixvq_Q7OBcZAP4iC9nDGr0BlyeMykLdWoCJNtZqe5RaikQN3tbX_fmisZfSpw0ntTGRyERxBK7chNQnlsAu7-axJA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：EncapsGallery
- **收录日期**：2008-04-28
- **PoC 状态**：Not yet public

## 描述

EncapsGallery 2.0.2的core/misc.class.php中的file_upload 函数存在无限制文件上传漏洞，远程验证用户通过上传一个可执行扩展名的一个文件并向rwx_gallery目录的文件提交一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-1988
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2008-1988
- https://avd.aquasec.com/nvd/2008/cve-2008-1988/
- https://strobes.co/vi/cve/CVE-2008-1988
- https://exchange.xforce.ibmcloud.com/vulnerabilities/41949
- http://www.securityfocus.com/bid/28887
- http://secunia.com/advisories/29824
