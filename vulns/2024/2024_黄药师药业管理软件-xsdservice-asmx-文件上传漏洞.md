---
title: 黄药师药业管理软件 /XSDService.asmx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 黄药师药业管理软件
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ThgR6_shBIzmLnnIJjuy3_KUF7JEBmTSGjh0D5JRFWHsXrVOSG7SSzlNRtS7TTnuRBg0DjTuTcz2mm9Fj797Q-PNWRaMNMY1comFC0aMB96mlOVZBqlOQQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%BB%84%E8%8D%AF%E5%B8%88/%E8%8D%AF%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6UploadFile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148267572
- https://www.cvedetails.com/cve/CVE-2024-56829/
- https://github.com/adysec/POC/blob/main/wpoc/%E9%BB%84%E8%8D%AF%E5%B8%88/%E8%8D%AF%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6XSDService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3449196.html
- https://www.tutusec.com/545.html
- https://vuldb.com/zh/?id.289930
---

# 黄药师药业管理软件 /XSDService.asmx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ThgR6_shBIzmLnnIJjuy3_KUF7JEBmTSGjh0D5JRFWHsXrVOSG7SSzlNRtS7TTnuRBg0DjTuTcz2mm9Fj797Q-PNWRaMNMY1comFC0aMB96mlOVZBqlOQQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：黄药师药业管理软件
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

黄药师药业管理软件是一款专为药业管理设计的软件，提供全面的药品管理功能。系统的 /XSDService.asmx 接口存在文件上传漏洞，攻击者可利用该漏洞上传恶意文件，导致系统被入侵或敏感数据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%BB%84%E8%8D%AF%E5%B8%88/%E8%8D%AF%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6UploadFile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148267572
- https://www.cvedetails.com/cve/CVE-2024-56829/
- https://github.com/adysec/POC/blob/main/wpoc/%E9%BB%84%E8%8D%AF%E5%B8%88/%E8%8D%AF%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6XSDService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3449196.html
- https://www.tutusec.com/545.html
- https://vuldb.com/zh/?id.289930
