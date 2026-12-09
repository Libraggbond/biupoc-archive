---
title: iScripts SocialWare任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: iScripts SocialWare
published: '2008-04-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/68ptYAGrwtdJhf4hsr6H7dAbL_tnWQnvOAulHYxK_XxPwdVjsW9Mm-bSTlqIwBedFXzPHS5qoMVCx4vPPy-6eMi9Fu_WTw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-1790
- https://www.exploit-db.com/exploits/14193
- https://cxsecurity.com/cveproduct/7245/12883/socialware/
- https://cve.imfht.com/detail/CVE-2008-1790
---

# iScripts SocialWare任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/68ptYAGrwtdJhf4hsr6H7dAbL_tnWQnvOAulHYxK_XxPwdVjsW9Mm-bSTlqIwBedFXzPHS5qoMVCx4vPPy-6eMi9Fu_WTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：iScripts SocialWare
- **收录日期**：2008-04-16
- **PoC 状态**：Not yet public

## 描述

iScripts SocialWare中存在无限制文件上传漏洞。远程授权管理员通过"管理设置" 功能中的一个精心设计的标示文件来上传任意文件。注意: 远程开发因为一个分离的SQL注入漏洞而变得便捷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-1790
- https://www.exploit-db.com/exploits/14193
- https://cxsecurity.com/cveproduct/7245/12883/socialware/
- https://cve.imfht.com/detail/CVE-2008-1790
