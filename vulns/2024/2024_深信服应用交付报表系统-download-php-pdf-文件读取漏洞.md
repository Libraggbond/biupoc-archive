---
title: 深信服应用交付报表系统 download.php pdf 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 深信服
product: 深信服应用交付报表系统
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qESYF7fQZyDNWFuropxwn19H5JIU9TkOAxXBGX-af2vENvfxGyCMFh8AeF34d-tAVInHSlfG8EksupcyJTs81QYXLEMijvIxIhvZ5HxmBre4SI1LiClNyrNEsex1sebS
references: []
---

# 深信服应用交付报表系统 download.php pdf 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qESYF7fQZyDNWFuropxwn19H5JIU9TkOAxXBGX-af2vENvfxGyCMFh8AeF34d-tAVInHSlfG8EksupcyJTs81QYXLEMijvIxIhvZ5HxmBre4SI1LiClNyrNEsex1sebS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：深信服应用交付报表系统
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

深信服应用交付 AD 实现了对各个数据中心、链路以及服务器状态的实时监控，并根据预设规则将用户的访问请求分配给相应的数据中心、 链路以及服务器。深信服应用交付 AD /report/download.php 文件存在任意文件读取漏洞，攻击者通过传入 pdf 参数可以下载服务器中的任意文件，泄漏服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
