---
title: 汉王EFaceGo /manage/intercom/..;/..;/manage/resourceUpload/upload.do 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,AI,HW-2025
vendor: 汉王
product: 汉王EFaceGo
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A45jCvn-Ga902F4dKaRZePKN1xq_y8I5dOMwEzYd3GmZnzRcZfqywv0hWpSEAcxozZekD55_z7LcQq6lYbdjc1SnLeW6GLwQ4Rs-hGTLFxHDcdpIH7dSvFd0HTm3o1mKEFlzc6txqQ
references:
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4236349.html
- https://cn-sec.com/archives/4231875.html
- https://cn-sec.com/archives/4279490.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.secevery.com/toBugInfo?id=1916800796299411457
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/9
---

# 汉王EFaceGo /manage/intercom/..;/..;/manage/resourceUpload/upload.do 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A45jCvn-Ga902F4dKaRZePKN1xq_y8I5dOMwEzYd3GmZnzRcZfqywv0hWpSEAcxozZekD55_z7LcQq6lYbdjc1SnLeW6GLwQ4Rs-hGTLFxHDcdpIH7dSvFd0HTm3o1mKEFlzc6txqQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,AI,HW-2025
- **影响产品**：汉王EFaceGo
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

汉王EFaceGo 是一款人脸识别相关的产品，提供高效的人脸识别和管理功能。该漏洞存在于其文件上传功能中，攻击者可以通过上传特制的JSP文件，执行恶意代码，实现服务器的远程控制，进而可能造成敏感信息泄露、数据篡改等危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4236349.html
- https://cn-sec.com/archives/4231875.html
- https://cn-sec.com/archives/4279490.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.secevery.com/toBugInfo?id=1916800796299411457
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/9
