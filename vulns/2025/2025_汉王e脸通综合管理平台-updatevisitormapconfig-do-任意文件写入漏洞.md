---
title: 汉王e脸通综合管理平台 updateVisitorMapConfig.do 任意文件写入漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-11 16:52:42'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bgEBI2veiW-OV-R6zFvf1FbaMR_Jw7bhuDv9aYzLS6Z2iMZxcCEcTCALwIaE7L-SFDYDhI07ki6pk0gbJLkeqKqg1_DAN2PuNeMvIzuenG_R_89uaa4iCdHYE9nWlVdq5mpA-TGdKIZNF1INIw
references:
- https://mrxn.net/jswz/hanvon-efacego-updateVisitorMapConfig-upload-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/4420167.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 汉王e脸通综合管理平台 updateVisitorMapConfig.do 任意文件写入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bgEBI2veiW-OV-R6zFvf1FbaMR_Jw7bhuDv9aYzLS6Z2iMZxcCEcTCALwIaE7L-SFDYDhI07ki6pk0gbJLkeqKqg1_DAN2PuNeMvIzuenG_R_89uaa4iCdHYE9nWlVdq5mpA-TGdKIZNF1INIw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-11 16:52:42
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-updateVisitorMapConfig-upload-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/4420167.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
- https://zhuanlan.zhihu.com/p/1932214870562047555
