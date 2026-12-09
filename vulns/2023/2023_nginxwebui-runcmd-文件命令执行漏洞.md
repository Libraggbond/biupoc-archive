---
title: nginxWebUI runCmd 文件命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: nginxWebUI
published: '2023-05-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NkydNYzxlBiGU1nlbnjhxl7yC4bw_pSKYnwp0tIgwckTf41CEkf6OfZQ13cjAn6TiFX2GzfhIFgWm0IjkQkE5mIHhD2i
references:
- https://gobysec.net/updates#nginxWebUI
---

# nginxWebUI runCmd 文件命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NkydNYzxlBiGU1nlbnjhxl7yC4bw_pSKYnwp0tIgwckTf41CEkf6OfZQ13cjAn6TiFX2GzfhIFgWm0IjkQkE5mIHhD2i) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：nginxWebUI
- **收录日期**：2023-05-12
- **PoC 状态**：Not yet public

## 描述

nginxWebUI是一款图形化管理nginx配置得工具，可以使用网页来快速配置nginx的各项功能，包括http协议转发， tcp协议转发，反向代理，负载均衡，静态html服务器，ssl证书自动申请、续签、配置等， 配置好后可一建生成nginx.conf文件，同时可控制nginx使用此文件进行启动与重载，完成对nginx的图形化控制闭环。攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#nginxWebUI
