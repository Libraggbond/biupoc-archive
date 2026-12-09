---
title: EkinBoard 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: EkinBoard
published: '2009-09-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HncG2yHLjz-SPPmXRBMjF3_sz-Ns-cjmrD0Fx4vuh2iV5KeYj0aTKwB-muemwsZXXuBNJ2KcckEKqcuYJA
references:
- https://www.exploit-db.com/exploits/4859
- https://nvd.nist.gov/vuln/detail/CVE-2008-7157
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2008-7157
- https://github.com/adysec/POC/blob/main/wpoc/eking%E7%AE%A1%E7%90%86%E6%98%93/eking%E7%AE%A1%E7%90%86%E6%98%93FileUpload%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/hackoadmin/POC2/blob/main/eking%E7%AE%A1%E7%90%86%E6%98%93/eking%E7%AE%A1%E7%90%86%E6%98%93Html5Upload%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# EkinBoard 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HncG2yHLjz-SPPmXRBMjF3_sz-Ns-cjmrD0Fx4vuh2iV5KeYj0aTKwB-muemwsZXXuBNJ2KcckEKqcuYJA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：EkinBoard
- **收录日期**：2009-09-03
- **PoC 状态**：Not yet public

## 描述

EkinBoard 1.1.0及之前版本存在未限制文件上传漏洞。远程攻击者可以通过先上传一个带有可执行性扩展名的avatar文件，然后再借助一个对uploaded/avatars/中的文件的直接请求来访问它，从而实现任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/4859
- https://nvd.nist.gov/vuln/detail/CVE-2008-7157
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2008-7157
- https://github.com/adysec/POC/blob/main/wpoc/eking%E7%AE%A1%E7%90%86%E6%98%93/eking%E7%AE%A1%E7%90%86%E6%98%93FileUpload%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/hackoadmin/POC2/blob/main/eking%E7%AE%A1%E7%90%86%E6%98%93/eking%E7%AE%A1%E7%90%86%E6%98%93Html5Upload%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
