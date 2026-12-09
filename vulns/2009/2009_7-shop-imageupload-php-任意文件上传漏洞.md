---
title: 7-Shop 'imageupload.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: SHOP++
published: '2009-05-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5VbemBVEaK-v7twIn6DaD0GT9VdqyoKPgcFPgHF24D19-lyeDritSoNMjy97mTUjQGcbT7bWsL3JaDKdbl4nmQhCCeyZ0_-jUbwZ
references:
- https://cve.imfht.com/detail/CVE-2008-6806
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46184
- https://www.exploit-db.com/exploits/6866
- https://www.threatquarters.com/cves/CVE-2008-6806
- https://cve.imfht.com/detail/CVE-2008-6806?lang=en
---

# 7-Shop 'imageupload.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5VbemBVEaK-v7twIn6DaD0GT9VdqyoKPgcFPgHF24D19-lyeDritSoNMjy97mTUjQGcbT7bWsL3JaDKdbl4nmQhCCeyZ0_-jUbwZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：SHOP++
- **收录日期**：2009-05-13
- **PoC 状态**：Not yet public

## 描述

7Shop是一个简单而全面的在线商店系统。 7Shop1.1版本及其早期版本的includes/imageupload.php中存在无限制文件上传漏洞。远程攻击者通过上传一个具有可执行跨战幕的文件并通过对images/artikel/的文件提交一个直接的请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2008-6806
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46184
- https://www.exploit-db.com/exploits/6866
- https://www.threatquarters.com/cves/CVE-2008-6806
- https://cve.imfht.com/detail/CVE-2008-6806?lang=en
