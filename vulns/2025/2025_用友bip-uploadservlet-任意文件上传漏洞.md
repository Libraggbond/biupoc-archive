---
title: 用友BIP uploadServlet 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友BIP
published: '2025-07-11 15:06:31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NUq-UYoizv6sALW7TQLCuBxXThzY2LV8rHt6l6a45hh6KQYb91cBV8uCqQarX_zUnTnrbHjxr6BuDXfgOTLH9onPoSOfWSCBroLd
references:
- https://zhuanlan.zhihu.com/p/2004168087210063567
- https://github.com/novysodope/fupo_for_yonyou
- https://www.cnblogs.com/0day-li/p/19007070
- https://mrxn.net/jswz/yonyou-ncc-LfwFileUploadServlet-rce.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-GRP-U8-UploadFileData-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 用友BIP uploadServlet 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NUq-UYoizv6sALW7TQLCuBxXThzY2LV8rHt6l6a45hh6KQYb91cBV8uCqQarX_zUnTnrbHjxr6BuDXfgOTLH9onPoSOfWSCBroLd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友BIP
- **收录日期**：2025-07-11 15:06:31
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/2004168087210063567
- https://github.com/novysodope/fupo_for_yonyou
- https://www.cnblogs.com/0day-li/p/19007070
- https://mrxn.net/jswz/yonyou-ncc-LfwFileUploadServlet-rce.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-GRP-U8-UploadFileData-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
