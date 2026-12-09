---
title: 百易云资产管理运营系统 /mobilefront/c/2.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 百易
product: 百易云资产管理运营系统
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/N5fcvi2wBbng2MLUa6fMYw-NUtxZ6qpm8h0kjMNlCq3jxjQF3LQTsQKRSXAk59ttYhDrc90JIcKgze8j508kyh5xbVRQRU-ysT2lHnkSMbYIuj6sIA8ToTcJcjW0yrX9Wj_FVIV2mYIcSA
references:
- https://www.secevery.com/toBugInfo?id=1859551054444412930
- https://cn-sec.com/archives/3491531.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%B5%84%E7%AE%A1%E4%BA%91/%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fmobilefront2%E5%89%8D%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3438369.html
- https://blog.csdn.net/IDHALASHAO/article/details/144032421
- https://axsec.blog.csdn.net/article/details/144029724
- https://download.csdn.net/blog/column/10118303/144029724
- https://bdziyi.com/54462/
---

# 百易云资产管理运营系统 /mobilefront/c/2.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N5fcvi2wBbng2MLUa6fMYw-NUtxZ6qpm8h0kjMNlCq3jxjQF3LQTsQKRSXAk59ttYhDrc90JIcKgze8j508kyh5xbVRQRU-ysT2lHnkSMbYIuj6sIA8ToTcJcjW0yrX9Wj_FVIV2mYIcSA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：百易云资产管理运营系统
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1859551054444412930
- https://cn-sec.com/archives/3491531.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%B5%84%E7%AE%A1%E4%BA%91/%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fmobilefront2%E5%89%8D%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3438369.html
- https://blog.csdn.net/IDHALASHAO/article/details/144032421
- https://axsec.blog.csdn.net/article/details/144029724
- https://download.csdn.net/blog/column/10118303/144029724
- https://bdziyi.com/54462/
