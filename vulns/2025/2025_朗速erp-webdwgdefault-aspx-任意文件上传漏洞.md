---
title: 朗速ERP WebDwgDefault.aspx 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 朗速ERP
published: '2025-06-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JtbOH03lTFujj4nWxFiiUL5RlBtUkvN86TEEIk-VSET2P2IP1NIWiC4RaUytjiEtgcI63Inv539DOqH-EA2HAZMYvvXvn3EkI4PKbqvLigA
references:
- https://cn-sec.com/archives/4111110.html
- https://cn-sec.com/archives/4114735.html
- https://cn-sec.com/archives/5023496.html
- https://xvi.vulbox.com/detail/1927982785302237184
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/tag/%E6%9C%97%E9%80%9Ferp
---

# 朗速ERP WebDwgDefault.aspx 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JtbOH03lTFujj4nWxFiiUL5RlBtUkvN86TEEIk-VSET2P2IP1NIWiC4RaUytjiEtgcI63Inv539DOqH-EA2HAZMYvvXvn3EkI4PKbqvLigA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：朗速ERP
- **收录日期**：2025-06-04
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4111110.html
- https://cn-sec.com/archives/4114735.html
- https://cn-sec.com/archives/5023496.html
- https://xvi.vulbox.com/detail/1927982785302237184
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/tag/%E6%9C%97%E9%80%9Ferp
