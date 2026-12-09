---
title: Battle Blog 'admin/uploadform.asp'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Battle Blog
published: '2009-05-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tWRx-H5dfQePAnX0NNsoLvllWzfSUCVVjNUOmg9-MOruCyjc3wKRJoeDaHcMD7BBjBXO8RReejmGMTM6LI8ty2kNemmsXu6hu9CcV6R729kmKB1BpA
references:
- https://www.exploit-db.com/exploits/8647
- https://nvd.nist.gov/vuln/detail/CVE-2009-1609
- https://cve.imfht.com/detail/CVE-2009-1609?lang=en
- https://www.wafai.cn/vulnerabilities/CVE-2009-1609
- https://cve.imfht.com/detail/CVE-2009-1606?lang=en
- https://exchange.xforce.ibmcloud.com/vulnerabilities/50400
---

# Battle Blog 'admin/uploadform.asp'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tWRx-H5dfQePAnX0NNsoLvllWzfSUCVVjNUOmg9-MOruCyjc3wKRJoeDaHcMD7BBjBXO8RReejmGMTM6LI8ty2kNemmsXu6hu9CcV6R729kmKB1BpA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Battle Blog
- **收录日期**：2009-05-12
- **PoC 状态**：Not yet public

## 描述

Battle Blog是一款简单的博客管理工具。 Battle Blog 1.25版本的admin/uploadform.asp中存在无限制文件上传漏洞。远程攻击者通过上传一个具有可执行扩展名的文件并通过对该文件提交一个直接请求来读取，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/8647
- https://nvd.nist.gov/vuln/detail/CVE-2009-1609
- https://cve.imfht.com/detail/CVE-2009-1609?lang=en
- https://www.wafai.cn/vulnerabilities/CVE-2009-1609
- https://cve.imfht.com/detail/CVE-2009-1606?lang=en
- https://exchange.xforce.ibmcloud.com/vulnerabilities/50400
