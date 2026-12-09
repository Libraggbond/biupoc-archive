---
title: WordPress QuadMenu 插件 admin-ajax.php 文件 output 参数任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: wordpress
product: WordPress QuadMenu
published: '2023-06-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A-53JYb0dXBcbZLo5hgETx8yZ50IoP4zn0_8O3uzBa4oh-50taVbYTfTiDIEH6CEXjSHp8JMWLah2VcXv7qLEKCRPtzknuPgj_JQNncxmAt9dwYU-6UQiYxv-bosYyYqMUF3upTAAVXOkw
references:
- https://gobysec.net/updates#WordPress
---

# WordPress QuadMenu 插件 admin-ajax.php 文件 output 参数任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A-53JYb0dXBcbZLo5hgETx8yZ50IoP4zn0_8O3uzBa4oh-50taVbYTfTiDIEH6CEXjSHp8JMWLah2VcXv7qLEKCRPtzknuPgj_JQNncxmAt9dwYU-6UQiYxv-bosYyYqMUF3upTAAVXOkw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：WordPress QuadMenu
- **收录日期**：2023-06-30
- **PoC 状态**：Not yet public

## 描述

WordPress Plugin QuadMenu 是一款为主题开发人员设计的最佳响应式巨型菜单插件，具有可自定义的菜单布局和megamenu拖放字段。WordPress Plugin QuadMenu &lt;2.0.7版本存在任意文件上传漏洞，该漏洞源于compiler_save没有校验上传文件后缀，攻击者可上传木马获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#WordPress
