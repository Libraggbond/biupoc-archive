---
title: ITC IP网络广播服务平台 upload 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: ITC IP网络广播服务平台
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/H7tuSlAQtnZnpjNQJZvcGCP1f6R_CtNz0tlFQ6fk53amaR0NDDT1uBsBifrboIGtOpH0DsluhIkk8anEexEGCEVj1sHgfO88a3g1LCLzvSPVCfO-ou36Y1Y
references:
- https://github.com/adysec/POC/blob/main/wpoc/IP%E7%BD%91%E7%BB%9C%E5%B9%BF%E6%92%AD%E6%9C%8D%E5%8A%A1%E5%B9%B3%E5%8F%B0/IP%E7%BD%91%E7%BB%9C%E5%B9%BF%E6%92%AD%E6%9C%8D%E5%8A%A1%E5%B9%B3%E5%8F%B0upload%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_45790890/article/details/142079062
- https://www.ddpoc.com/DVB-2024-7033.html
- https://cn-sec.com/archives/3148325.html
- https://cn-sec.com/archives/3034958.html
- https://cn-sec.com/archives/3444303.html
- https://blog.csdn.net/qq_36618918/article/details/135474953
---

# ITC IP网络广播服务平台 upload 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H7tuSlAQtnZnpjNQJZvcGCP1f6R_CtNz0tlFQ6fk53amaR0NDDT1uBsBifrboIGtOpH0DsluhIkk8anEexEGCEVj1sHgfO88a3g1LCLzvSPVCfO-ou36Y1Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：ITC IP网络广播服务平台
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/IP%E7%BD%91%E7%BB%9C%E5%B9%BF%E6%92%AD%E6%9C%8D%E5%8A%A1%E5%B9%B3%E5%8F%B0/IP%E7%BD%91%E7%BB%9C%E5%B9%BF%E6%92%AD%E6%9C%8D%E5%8A%A1%E5%B9%B3%E5%8F%B0upload%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_45790890/article/details/142079062
- https://www.ddpoc.com/DVB-2024-7033.html
- https://cn-sec.com/archives/3148325.html
- https://cn-sec.com/archives/3034958.html
- https://cn-sec.com/archives/3444303.html
- https://blog.csdn.net/qq_36618918/article/details/135474953
