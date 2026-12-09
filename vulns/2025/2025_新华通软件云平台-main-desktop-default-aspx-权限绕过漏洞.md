---
title: 新华通软件云平台 /Main/Desktop/Default.aspx 权限绕过漏洞
cve: ''
severity: 高危
type: 权限绕过,AI,两高一弱2025
vendor: ''
product: 新华通软件云平台
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SarEgF4kVQZkfF9x3FrF4krISpAqBis3GQGlmPcuEKrKzW38kARtwLuHikQOUDAbuSvMNpLx0KZ0Bc54fDD4A0-xaotipXsPNtTsDvrfnr83YapRE9GE9pITB1N9LNupGA
references:
- https://cn-sec.com/archives/3110585.html
- https://github.com/dontian122/POC/blob/main/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E4%BA%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/4118280.html
- https://github.com/Nriver/wy876-POC
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://github.com/plbplbp/loudong001
---

# 新华通软件云平台 /Main/Desktop/Default.aspx 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SarEgF4kVQZkfF9x3FrF4krISpAqBis3GQGlmPcuEKrKzW38kARtwLuHikQOUDAbuSvMNpLx0KZ0Bc54fDD4A0-xaotipXsPNtTsDvrfnr83YapRE9GE9pITB1N9LNupGA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：权限绕过,AI,两高一弱2025
- **影响产品**：新华通软件云平台
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

珠海新华通软件股份有限公司云平台是一款面向企业和机构的综合管理平台，提供多种业务功能支持。该平台的 /Main/Desktop/Default.aspx 接口存在权限绕过漏洞，攻击者可以通过添加特定Cookie或修改请求参数，绕过身份验证直接访问后台管理界面，从而对系统安全构成严重威胁。此漏洞可能导致敏感数据泄露、权限提升以及系统被完全控制等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3110585.html
- https://github.com/dontian122/POC/blob/main/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E7%8F%A0%E6%B5%B7%E6%96%B0%E5%8D%8E%E9%80%9A%E8%BD%AF%E4%BB%B6%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E4%BA%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/4118280.html
- https://github.com/Nriver/wy876-POC
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://github.com/plbplbp/loudong001
