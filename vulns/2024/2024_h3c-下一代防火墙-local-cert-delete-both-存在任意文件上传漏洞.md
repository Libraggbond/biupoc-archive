---
title: H3C 下一代防火墙 local_cert_delete_both 存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 下一代防火墙
published: '2024-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HaOGaKHcfqn6ns2KkgMl0FXwHJyof_M67-SpQ5xrycLJNRHbsmJJdsHjFIieXbtVDz-bg4DatD7UHsdA1FJlAd3rxmIypbNFpka5jc8WeQHbNjFTOCC4KECZCmyAO6OLHr1VVS5MYQ
references:
- https://github.com/adysec/POC/blob/main/wpoc/H3C/H3C-SecPath%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99local_cert_delete_both%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhiliao.h3c.com/questions/dispcont/274851
- https://zhiliao.h3c.com/questions/dispcont/272095
- https://zhiliao.h3c.com/questions/dispcont/272106
- https://github.com/eeeeeeeeee-code/POC
- https://gitea.com/Run0nceEx/POC
- https://wiki.shikangsi.com/list/wiki/?page=21
- https://www.6cloudtech.com/portal/article/index/id/1325.html
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
---

# H3C 下一代防火墙 local_cert_delete_both 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HaOGaKHcfqn6ns2KkgMl0FXwHJyof_M67-SpQ5xrycLJNRHbsmJJdsHjFIieXbtVDz-bg4DatD7UHsdA1FJlAd3rxmIypbNFpka5jc8WeQHbNjFTOCC4KECZCmyAO6OLHr1VVS5MYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：下一代防火墙
- **收录日期**：2024-08-12
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/H3C/H3C-SecPath%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99local_cert_delete_both%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhiliao.h3c.com/questions/dispcont/274851
- https://zhiliao.h3c.com/questions/dispcont/272095
- https://zhiliao.h3c.com/questions/dispcont/272106
- https://github.com/eeeeeeeeee-code/POC
- https://gitea.com/Run0nceEx/POC
- https://wiki.shikangsi.com/list/wiki/?page=21
- https://www.6cloudtech.com/portal/article/index/id/1325.html
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
