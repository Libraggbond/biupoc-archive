---
title: WordPress SuperStoreFinder-wp 插件 import.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: wordpress
product: WordPress SuperStoreFinder-wp插件
published: '2023-06-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Gyya2v1neKMUn4nC-k8qI7tO4ZpitpNb9Xc5ui8dpY-uui5ItC159Ms1tuFFZCX2uN05yd5yUnEljb5f03v1K-zwdUWJ74yGeZL_c2HEoq-BThOpuLzzv2k5C58LoL8jcQ
references:
- https://gobysec.net/updates#WordPress
---

# WordPress SuperStoreFinder-wp 插件 import.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Gyya2v1neKMUn4nC-k8qI7tO4ZpitpNb9Xc5ui8dpY-uui5ItC159Ms1tuFFZCX2uN05yd5yUnEljb5f03v1K-zwdUWJ74yGeZL_c2HEoq-BThOpuLzzv2k5C58LoL8jcQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：WordPress SuperStoreFinder-wp插件
- **收录日期**：2023-06-30
- **PoC 状态**：Not yet public

## 描述

WordPress SuperStoreFinder-wp 是一款内置了精确的地理位置，让客户以最简单的方式路由和到达您的商店网点的插件。WordPress SuperStoreFinder-wp 插件没有正确检查文件上传，攻击者可以将Content-Type标头设置为text/csv，并使用双扩展来绕过现有的检查，攻击者可上传恶意文件获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#WordPress
