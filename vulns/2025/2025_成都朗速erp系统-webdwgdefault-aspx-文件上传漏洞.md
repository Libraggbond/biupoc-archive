---
title: 成都朗速ERP系统 /WebDwgDefault.aspx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,AI
vendor: ''
product: 成都朗速ERP系统
published: '2025-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mAgPiL7HwtBwMF0jwtekjP75OJiG-3jNN5VC-lHFjniNLmSgzGq5XMmNZ_bLeXNFfi-64ce-XgI8xwI5S0PcnMvOlDZYHbN3huowM6dDNyBdAC80QfaN
references:
- https://cn-sec.com/archives/4111110.html
- https://cn-sec.com/archives/4114735.html
- https://cn-sec.com/archives/4424780.html
- https://cn-sec.com/archives/tag/webdwgdefault
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.cnblogs.com/0neOr2eR0/p/18710054
- https://blog.csdn.net/user_hs/article/details/144821029
- https://github.com/adysec/POC/blob/main/wpoc/%E6%9C%97%E9%80%9FERP/%E6%9C%97%E9%80%9FERP%E7%B3%BB%E7%BB%9FFileUploadApi.ashx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# 成都朗速ERP系统 /WebDwgDefault.aspx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mAgPiL7HwtBwMF0jwtekjP75OJiG-3jNN5VC-lHFjniNLmSgzGq5XMmNZ_bLeXNFfi-64ce-XgI8xwI5S0PcnMvOlDZYHbN3huowM6dDNyBdAC80QfaN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,AI
- **影响产品**：成都朗速ERP系统
- **收录日期**：2025-06-06
- **PoC 状态**：Not yet public

## 描述

成都朗速ERP系统是一款企业资源计划管理系统，旨在提高企业管理效率。该系统的 /WebDwgDefault.aspx 存在任意文件上传漏洞，攻击者可利用该漏洞直接上传恶意脚本文件（如ASP木马），实现远程控制服务器、窃取核心数据、渗透内网等攻击。漏洞利用门槛极低，风险等级为严重（Critical）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4111110.html
- https://cn-sec.com/archives/4114735.html
- https://cn-sec.com/archives/4424780.html
- https://cn-sec.com/archives/tag/webdwgdefault
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.cnblogs.com/0neOr2eR0/p/18710054
- https://blog.csdn.net/user_hs/article/details/144821029
- https://github.com/adysec/POC/blob/main/wpoc/%E6%9C%97%E9%80%9FERP/%E6%9C%97%E9%80%9FERP%E7%B3%BB%E7%BB%9FFileUploadApi.ashx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
