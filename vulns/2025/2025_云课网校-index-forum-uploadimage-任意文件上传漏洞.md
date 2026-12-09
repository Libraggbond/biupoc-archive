---
title: 云课网校 /index/forum/uploadImage 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 云课网校
published: '2025-02-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yw9tddheox95SFwG8loenmX1Lljb6xpz-wrUx9eaf9kcnTBz3IzIZmseTSZHxw6D239b5aGWHnHOiL80JqSapTUp0CRpMHHwzpemy7aS8-oY9CF6a74vlHk
references:
- https://github.com/ibaiw/2024Hvv/blob/main/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9FuploadImage%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mvip.tophant.com/detail/1816025259300753408
- https://www.ddpoc.com/DVB-2024-7527.html
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(DVB-2024-6594).md
- https://deded.de/archives/7f6a45ef-3f5c-459c-a936-7b6db4026066
- https://www.secevery.com/toBugInfo?id=1816377311482781698
- https://cn-sec.com/archives/2999796.html
- https://github.com/zan8in/wy876-POC
- https://github.com/0day404/HV-2024-POC
---

# 云课网校 /index/forum/uploadImage 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yw9tddheox95SFwG8loenmX1Lljb6xpz-wrUx9eaf9kcnTBz3IzIZmseTSZHxw6D239b5aGWHnHOiL80JqSapTUp0CRpMHHwzpemy7aS8-oY9CF6a74vlHk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：云课网校
- **收录日期**：2025-02-07
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2024Hvv/blob/main/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9FuploadImage%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mvip.tophant.com/detail/1816025259300753408
- https://www.ddpoc.com/DVB-2024-7527.html
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(DVB-2024-6594).md
- https://deded.de/archives/7f6a45ef-3f5c-459c-a936-7b6db4026066
- https://www.secevery.com/toBugInfo?id=1816377311482781698
- https://cn-sec.com/archives/2999796.html
- https://github.com/zan8in/wy876-POC
- https://github.com/0day404/HV-2024-POC
