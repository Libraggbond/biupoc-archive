---
title: 汉王EFaceGo upload.do 任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 汉王
product: 汉王EFaceGo
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/48LZM54AqO0hRmp2xUUpNj_txnxcbMC53I52PmeafZdayyCK3fbdcka_1C10Ap6_CX788gWebXRlkow6Ya-bVTopvaTSvRixAapL
references:
- https://cn-sec.com/archives/4231875.html
- https://cn-sec.com/archives/4236349.html
- https://cn-sec.com/archives/4279490.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/4444068.html
- https://www.ddpoc.com/DVB-2025-9564.html
- https://github.com/kk12-30/2025hvv
---

# 汉王EFaceGo upload.do 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/48LZM54AqO0hRmp2xUUpNj_txnxcbMC53I52PmeafZdayyCK3fbdcka_1C10Ap6_CX788gWebXRlkow6Ya-bVTopvaTSvRixAapL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：汉王EFaceGo
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

汉王EFaceGo upload.do 接口存在文件上传漏洞，未经身份攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4231875.html
- https://cn-sec.com/archives/4236349.html
- https://cn-sec.com/archives/4279490.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/4444068.html
- https://www.ddpoc.com/DVB-2025-9564.html
- https://github.com/kk12-30/2025hvv
