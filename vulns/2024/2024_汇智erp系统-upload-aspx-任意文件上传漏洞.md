---
title: 汇智ERP系统 Upload.aspx 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 汇智ERP系统
published: '2024-11-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/T-nJrZbK9ve2aA0wqKtLJEr1Qrt-7It9BWYUHbia3rcRur1gttPWUEk9lSZL7OW1DFG_Vgsp1NSOCPPUGlFZT3bQWDxL9s9OesOtEzy-cg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B1%87%E6%99%BAERP/%E6%B1%87%E6%99%BAERP%E7%B3%BB%E7%BB%9FUpload.aspx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859075424359596033
- https://github.com/Sec-Fork/POC-20240918
- https://www.cnblogs.com/0neOr2eR0/p/18711125
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B1%87%E6%99%BAERP%20filehandle.aspx%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 汇智ERP系统 Upload.aspx 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T-nJrZbK9ve2aA0wqKtLJEr1Qrt-7It9BWYUHbia3rcRur1gttPWUEk9lSZL7OW1DFG_Vgsp1NSOCPPUGlFZT3bQWDxL9s9OesOtEzy-cg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：汇智ERP系统
- **收录日期**：2024-11-20
- **PoC 状态**：Not yet public

## 描述

汇智企业资源管理系统Upload.aspx存在文件上传漏洞，攻击者可未授权上传webshell木马文件获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%B1%87%E6%99%BAERP/%E6%B1%87%E6%99%BAERP%E7%B3%BB%E7%BB%9FUpload.aspx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859075424359596033
- https://github.com/Sec-Fork/POC-20240918
- https://www.cnblogs.com/0neOr2eR0/p/18711125
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B1%87%E6%99%BAERP%20filehandle.aspx%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
