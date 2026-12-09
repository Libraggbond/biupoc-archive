---
title: 用友NC /portal/pt/infopathimport/importExcelTemplate pageId 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友NC
published: '2025-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7koBEU_k1e34ZHrVTeSzYYFbYYnhjZjTc7nguwrTupGCSTUcBEfz-wze8W_yketDSlw8rwRWHMweM6mWmzBWde3rbmkIMZsF__NpbEi4Zkqr-CMV2wQRrLA4Z1sXW8RRW2SnaA
references:
- https://mrxn.net/jswz/yonyou-nc-importExcelTemplate-upload-rce.html
- https://mrxn.net/jswz/yonyou-importExcelTemplate-upload-rce.html
- https://cn-sec.com/archives/4395763.html
- https://cn-sec.com/archives/5041754.html
- https://blog.csdn.net/m0_62828084/article/details/145720536
- https://www.cnblogs.com/cn-gov/p/14134013.html
- https://cn-sec.com/archives/3135973.html
---

# 用友NC /portal/pt/infopathimport/importExcelTemplate pageId 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7koBEU_k1e34ZHrVTeSzYYFbYYnhjZjTc7nguwrTupGCSTUcBEfz-wze8W_yketDSlw8rwRWHMweM6mWmzBWde3rbmkIMZsF__NpbEi4Zkqr-CMV2wQRrLA4Z1sXW8RRW2SnaA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友NC
- **收录日期**：2025-11-03
- **PoC 状态**：Not yet public

## 描述

用友NC是一款企业级管理软件，广泛应用于财务、供应链等领域。其importExcelTemplate模块存在任意文件上传漏洞，由于未对上传文件的类型、后缀及内容进行校验，攻击者可构造恶意请求上传任意文件至服务器，进而实现远程代码执行或服务器控制。该漏洞利用简便且危害严重，建议企业立即排查受影响系统并应用安全补丁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-importExcelTemplate-upload-rce.html
- https://mrxn.net/jswz/yonyou-importExcelTemplate-upload-rce.html
- https://cn-sec.com/archives/4395763.html
- https://cn-sec.com/archives/5041754.html
- https://blog.csdn.net/m0_62828084/article/details/145720536
- https://www.cnblogs.com/cn-gov/p/14134013.html
- https://cn-sec.com/archives/3135973.html
