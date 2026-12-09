---
title: Huawei VPN umweb 接口任意文件读取漏洞
cve: ''
severity: 严重
type: 文件读取
vendor: 华为
product: Huawei VPN
published: '2025-05-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Tu0y4W69PmVTOwqiWinIW2JXp-VEKZpsSYo52vhaffzxjo48Wml7M6fh7IO7dfAYmrl9voiz3eZiqXZR8NEfbf61BURqr4rLwn0
references:
- https://bbs.sangfor.com.cn/forum.php?mod=viewthread&tid=307189
- https://github.com/zan8in/wy876-POC/blob/main/%E5%8D%8E%E4%B8%BAAuth-Http%20Serve/%E5%8D%8E%E4%B8%BAAuth-Http%20Serve%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://juejin.cn/post/7317854227748388864
- https://cn-sec.com/archives/2238798.html
- https://cn-sec.com/archives/2246823.html
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/huawei/huawei-auth-http-server-fileread.yaml
- https://cn-sec.com/archives/4841696.html
- https://cn-sec.com/archives/2319572.html
---

# Huawei VPN umweb 接口任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Tu0y4W69PmVTOwqiWinIW2JXp-VEKZpsSYo52vhaffzxjo48Wml7M6fh7IO7dfAYmrl9voiz3eZiqXZR8NEfbf61BURqr4rLwn0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取
- **影响产品**：Huawei VPN
- **收录日期**：2025-05-30
- **PoC 状态**：Not yet public

## 描述

Huawei&nbsp; VPN是华为技术有限公司开发的一款Huawei&nbsp; VPN Web管理平台，在公用互联网中建立一个临时的、安全的通讯连接网络，并对数据加密传输，确保网络安全。该漏洞可以导致任意读取泄露源码、数据库配置文件、服务器文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bbs.sangfor.com.cn/forum.php?mod=viewthread&tid=307189
- https://github.com/zan8in/wy876-POC/blob/main/%E5%8D%8E%E4%B8%BAAuth-Http%20Serve/%E5%8D%8E%E4%B8%BAAuth-Http%20Serve%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://juejin.cn/post/7317854227748388864
- https://cn-sec.com/archives/2238798.html
- https://cn-sec.com/archives/2246823.html
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/huawei/huawei-auth-http-server-fileread.yaml
- https://cn-sec.com/archives/4841696.html
- https://cn-sec.com/archives/2319572.html
