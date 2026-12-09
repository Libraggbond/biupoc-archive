---
title: CEDET远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: CEDET
published: '2012-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/G01EiV-mQ86LvIYtH43THYHu8a_C-vuy2-E0nEGM6B3KN_XUqchkFMC3o83H6CgOUUgAVI3vUiQ
references:
- https://cve.imfht.com/detail/CVE-2012-0035
- https://www.cnvd.org.cn/flaw/show/CNVD-2012-0085
- https://cedet.sourceforge.net/
---

# CEDET远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G01EiV-mQ86LvIYtH43THYHu8a_C-vuy2-E0nEGM6B3KN_XUqchkFMC3o83H6CgOUUgAVI3vUiQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：CEDET
- **收录日期**：2012-01-19
- **PoC 状态**：Not yet public

## 描述

CEDET中存在漏洞，该漏洞源于在同一目录下访问其他文件时CEDET的EDE"Project.ede"文件自动加载。攻击者可利用该漏洞操控用户的系统，通过诱骗用户打开包含恶意EDE项目的文件来执行任意LISP代码。CEDET1.0版本中存在该漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2012-0035
- https://www.cnvd.org.cn/flaw/show/CNVD-2012-0085
- https://cedet.sourceforge.net/
