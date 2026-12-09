---
title: 金盘微信管理平台 /mobile/pages/admin/tools/file/download.jsp 文件读取漏洞
cve: ''
severity: 严重
type: 文件读取
vendor: 腾讯
product: 金盘微信管理平台
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FXqc8BmBvWCCJEVICMUfbjRkoYWoaa_gIgVAM-MMtGfBDNnpvbr1Iu1isgVBKmj7ZdS-Tsk7Xl0cNOHcpJRwocXwsbbBb2yA3gkJYeglcDkPZmLPc11zdhzJ6dI69daNuLSi8yG1jL-SR9QqsSRr7PmV
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E7%9B%98/%E9%87%91%E7%9B%98%E5%BE%AE%E4%BF%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0download.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E7%9B%98/%E9%87%91%E7%9B%98%E7%A7%BB%E5%8A%A8%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%B3%BB%E7%BB%9Fdownload.jsp%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2090983.html
- https://blog.csdn.net/xc_214/article/details/143381726
---

# 金盘微信管理平台 /mobile/pages/admin/tools/file/download.jsp 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FXqc8BmBvWCCJEVICMUfbjRkoYWoaa_gIgVAM-MMtGfBDNnpvbr1Iu1isgVBKmj7ZdS-Tsk7Xl0cNOHcpJRwocXwsbbBb2yA3gkJYeglcDkPZmLPc11zdhzJ6dI69daNuLSi8yG1jL-SR9QqsSRr7PmV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取
- **影响产品**：金盘微信管理平台
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

北京金盘鹏图软件技术有限公司是专门从事图书馆信息自动化产品的研制开发、推广应用和系统维护的高新技术企业。公司主要业务是面向全国各高校图书馆、政府机关、军队院校、科研机关、大中型企业情报和信息服务机构等部门提供商品化的信息系统、信息系统设计、信息系统产品开发、软件系统集成和服务。金盘微信管理平台download.jsp任意文件读取漏洞，通过该漏洞读取数据库配置文件等

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E7%9B%98/%E9%87%91%E7%9B%98%E5%BE%AE%E4%BF%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0download.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E7%9B%98/%E9%87%91%E7%9B%98%E7%A7%BB%E5%8A%A8%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%B3%BB%E7%BB%9Fdownload.jsp%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2090983.html
- https://blog.csdn.net/xc_214/article/details/143381726
