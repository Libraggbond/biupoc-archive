---
title: MetaCRM 客户关系管理系统 sendsms.jsp 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: MetaCRM客户关系管理系统
published: '2025-06-27 16:14:36'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/umCf5G4DtGFqUwmBG15gy-7Ax2lVHZU-Q70h3fljYMyHaVLdCE9B2dUV2oaWCs57d1rsluhuHbcX2bz2hSYQby0sAxZT2XvCtQc_2musllFa2MD-ceYj99XsErYQa6j8
references:
- https://mrxn.net/jswz/metasoft-business-sendsms-upload-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.knowsafe.com/ti/info/0/998722
- https://github.com/FightingLzn9/vul/blob/main/MetaCRM-Upload-7.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-48512
- https://leeyuxun.github.io/MetaCRM6%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/2722860.html
- https://vuldb.com/?id.316994
- https://nvd.nist.gov/vuln/detail/CVE-2025-7880
- https://github.com/advisories/GHSA-6329-8qfc-vx95
---

# MetaCRM 客户关系管理系统 sendsms.jsp 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/umCf5G4DtGFqUwmBG15gy-7Ax2lVHZU-Q70h3fljYMyHaVLdCE9B2dUV2oaWCs57d1rsluhuHbcX2bz2hSYQby0sAxZT2XvCtQc_2musllFa2MD-ceYj99XsErYQa6j8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：MetaCRM客户关系管理系统
- **收录日期**：2025-06-27 16:14:36
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/metasoft-business-sendsms-upload-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.knowsafe.com/ti/info/0/998722
- https://github.com/FightingLzn9/vul/blob/main/MetaCRM-Upload-7.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-48512
- https://leeyuxun.github.io/MetaCRM6%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/2722860.html
- https://vuldb.com/?id.316994
- https://nvd.nist.gov/vuln/detail/CVE-2025-7880
- https://github.com/advisories/GHSA-6329-8qfc-vx95
