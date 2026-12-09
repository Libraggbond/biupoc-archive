---
title: MetInfo /app/system/entrance.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: metinfo
product: MetInfo
published: '2024-12-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0boI4L2er7afuYC8jlHvsbtzeuK8KLcpASWd9LNRCnl2zJp44_Zqenx8ZGCIntzzmFfQhGD03CXAPJ7jl6zdPiHk3NBJC-l4ZUO1mMhPS7MX1SRw
references:
- https://www.secevery.com/toBugInfo?id=1866398681513377794
- https://cn.t00ls.com/articles-22947.html
- http://www.yulegeyu.com/2019/06/18/Metinfo6-Arbitrary-File-Upload-Via-Iconv-Truncate/
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-21993
- https://avd.aliyun.com/product?prod=metinfo&page=2
---

# MetInfo /app/system/entrance.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0boI4L2er7afuYC8jlHvsbtzeuK8KLcpASWd9LNRCnl2zJp44_Zqenx8ZGCIntzzmFfQhGD03CXAPJ7jl6zdPiHk3NBJC-l4ZUO1mMhPS7MX1SRw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：MetInfo
- **收录日期**：2024-12-10
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1866398681513377794
- https://cn.t00ls.com/articles-22947.html
- http://www.yulegeyu.com/2019/06/18/Metinfo6-Arbitrary-File-Upload-Via-Iconv-Truncate/
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-21993
- https://avd.aliyun.com/product?prod=metinfo&page=2
