---
title: 用友 NC nc.file.pub.imple.FileUploadServlet 接口远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 用友
product: 用友NC
published: '2023-11-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uH5LNBx6gHfj0PYlfA4e0pJEJTwBwEkADOWu6Uw7EECuKgVOw9EIJBXK08rltP2ZiFRACCKw5sJNxLLVwBXw376MNs2-FnxDI5y05g8RzfIMYosgI0mWB50ceVfVkB5InkMWPl8
references:
- https://gobysec.net/updates#UFIDA
---

# 用友 NC nc.file.pub.imple.FileUploadServlet 接口远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uH5LNBx6gHfj0PYlfA4e0pJEJTwBwEkADOWu6Uw7EECuKgVOw9EIJBXK08rltP2ZiFRACCKw5sJNxLLVwBXw376MNs2-FnxDI5y05g8RzfIMYosgI0mWB50ceVfVkB5InkMWPl8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：用友NC
- **收录日期**：2023-11-02
- **PoC 状态**：Not yet public

## 描述

用友 NC 是用友网络科技股份有限公司开发的一款大型企业数字化平台。用友 NC nc.file.pub.imple.FileUploadServlet 反序列化漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#UFIDA
