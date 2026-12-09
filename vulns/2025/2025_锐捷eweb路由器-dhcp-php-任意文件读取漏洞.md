---
title: 锐捷EWEB路由器 dhcp.php 任意文件读取漏洞
cve: ''
severity: 低危
type: 任意文件下载
vendor: 锐捷
product: 锐捷EWEB路由器
published: '2025-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/raip3GsYImpHOMI18-uqou6_bCOOJZSUvdb7BKceEgipn5b28F0PbxHMiIb5L4dHZnEY9HPSwdK76gB-Urc3hGc2908cTvZYU0et-Pno8Ak
references:
- https://mrxn.net/jswz/ruijieweb-dhcp-fileread.html
- http://cn-sec.com/archives/4381006.html
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-08421
- https://github.com/wgpsec/peiqi-wiki/blob/master/PeiQi_Wiki/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E9%94%90%E6%8D%B7/README.md
- https://mrxn.net/jswz/ruijieweb-ipam-fileread.html
---

# 锐捷EWEB路由器 dhcp.php 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/raip3GsYImpHOMI18-uqou6_bCOOJZSUvdb7BKceEgipn5b28F0PbxHMiIb5L4dHZnEY9HPSwdK76gB-Urc3hGc2908cTvZYU0et-Pno8Ak) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：任意文件下载
- **影响产品**：锐捷EWEB路由器
- **收录日期**：2025-08-19
- **PoC 状态**：Not yet public

## 描述

攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/ruijieweb-dhcp-fileread.html
- http://cn-sec.com/archives/4381006.html
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-08421
- https://github.com/wgpsec/peiqi-wiki/blob/master/PeiQi_Wiki/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E9%94%90%E6%8D%B7/README.md
- https://mrxn.net/jswz/ruijieweb-ipam-fileread.html
