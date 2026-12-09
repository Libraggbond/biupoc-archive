---
title: ShowDoc zipslip 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: star7th
product: ShowDoc
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ayKtjkR45pDh4Uuk4ME5Fby6rsoXCl67UetTapXNBMgPU6huIACROlYXPpGuftGDK9mdb2209RPvsXXmJA
references:
- https://www.secevery.com/toBugInfo?id=1867470734362460162
- https://github.com/tzwlhack/Vulnerability/blob/main/ShowDoc%20%E5%89%8D%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/MzzdToT/showdoc_fileupload
- https://zgao.top/showdoc-%E5%A4%9A%E4%B8%AAsql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/03-%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/showdoc/showdoc%E7%9A%84api_page%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0getshell/
- https://avd.aliyun.com/detail?id=AVD-2025-0520
- https://cve.imfht.com/detail/CVE-2025-0520
- https://www.ithome.com.tw/news/175093
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/ShowDoc-%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0-CNVD-2020-26585.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-93899
- https://github.com/star7th/showdoc/issues/1406
- https://www.vulncheck.com/advisories/showdoc-unauthenticated-file-upload-rce
---

# ShowDoc zipslip 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ayKtjkR45pDh4Uuk4ME5Fby6rsoXCl67UetTapXNBMgPU6huIACROlYXPpGuftGDK9mdb2209RPvsXXmJA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：ShowDoc
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1867470734362460162
- https://github.com/tzwlhack/Vulnerability/blob/main/ShowDoc%20%E5%89%8D%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/MzzdToT/showdoc_fileupload
- https://zgao.top/showdoc-%E5%A4%9A%E4%B8%AAsql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/03-%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/showdoc/showdoc%E7%9A%84api_page%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0getshell/
- https://avd.aliyun.com/detail?id=AVD-2025-0520
- https://cve.imfht.com/detail/CVE-2025-0520
- https://www.ithome.com.tw/news/175093
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/ShowDoc-%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0-CNVD-2020-26585.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-93899
- https://github.com/star7th/showdoc/issues/1406
- https://www.vulncheck.com/advisories/showdoc-unauthenticated-file-upload-rce
