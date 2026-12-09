---
title: 和丰多媒体信息发布系统 /QH.aspx 文件 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 和丰多媒体信息发布系统
published: '2024-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WsrrE15F5r0yn38x0xriyOEX-_1sVciyxHybSP3qR24PqDU9IIHXBc5Mv0DxfR9L3HdvOpy0RF1ihkJ_si_SykbGpCYk0Y_rmgplv8eBp3LSMAmV9LYxvgBTF6g
references:
- https://gobysec.net/updates#howfor
---

# 和丰多媒体信息发布系统 /QH.aspx 文件 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WsrrE15F5r0yn38x0xriyOEX-_1sVciyxHybSP3qR24PqDU9IIHXBc5Mv0DxfR9L3HdvOpy0RF1ihkJ_si_SykbGpCYk0Y_rmgplv8eBp3LSMAmV9LYxvgBTF6g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：和丰多媒体信息发布系统
- **收录日期**：2024-05-17
- **PoC 状态**：Not yet public

## 描述

和丰多媒体信息发布系统也称数字标牌（Digital Signage），是指通过大屏幕终端显示设备，发布商业、财经和娱乐信息的多媒体专业视听系统，常被称为除纸张媒体、电台、电视、互联网之外的“第五媒体”。该系统基于Web的全B/S先进架构，支持大用户数、大并发数及权限管理，可以同时连接数千、上万个播放终端。和丰多媒体信息发布系统 QH.aspx 接口存在文件上传漏洞，未经身份验证的远程攻击者可利用此漏洞上传任意后门文件，执行恶意指令，从而获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#howfor
