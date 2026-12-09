---
title: 用友NC saveXmlToFIleServlet 任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 用友
product: 用友NC
published: '2024-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l-i_ZWpubS4KBnlmiL92XZ7_SEUVwHHDdurbGrkipQy5xml3yphj2R7XNpy_d0za1tOcWK1JR-VnUIFJUAD4itMI7kCKh8A_STy6eu6XHtjC
references:
- https://www.ddpoc.com/DVB-2024-6620.html
---

# 用友NC saveXmlToFIleServlet 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l-i_ZWpubS4KBnlmiL92XZ7_SEUVwHHDdurbGrkipQy5xml3yphj2R7XNpy_d0za1tOcWK1JR-VnUIFJUAD4itMI7kCKh8A_STy6eu6XHtjC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：用友NC
- **收录日期**：2024-04-03
- **PoC 状态**：Not yet public

## 描述

用友UFIDA-NC是一款企业管理软件，由用友软件开发和推出。该软件提供了一套完整的企业管理解决方案，包括财务管理、人力资源管理、供应链管理、生产管理等功能模块，可以帮助企业实现全面的管理和运营。用友NC系统可利用saveXmlToFIleServlet接口中的filename参数实现任意文件上传，此漏洞可以给NC服务器预埋后门，从而可以随意操作服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6620.html
