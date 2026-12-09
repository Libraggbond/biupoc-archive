---
title: 帆软报表 get_geo_json 存在任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 帆软
product: 帆软FineReport报表
published: '2022-12-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4Ah4XNtCTLmFiUW34lN4-AKZSUsbKnZfoxkF_V-IB-QKTMkbbdDr8lgKgV3M4jh2gqZKC8hSjmJg7fZP_cmIy6inEYhfk1C84X6ekhE-Lec9xE8
references:
- https://github.com/adminlove520/pocWiki/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%20V8%20get_geo_json%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/banana/article/details/154470127
- https://github.com/0day404/HV-2024-POC/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%20V8%20get_geo_json%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cloud.baidu.com/article/2864929
- https://blog.csdn.net/huangyongkang666/article/details/128762993
- https://cn-sec.com/archives/3086283.html
- https://github.com/tzwlhack/Vulnerability/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%20v8.0%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%20CNVD-2018-04757.md
- https://cn-sec.com/archives/2933570.html
- https://blog.csdn.net/jj890/article/details/150407095
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/FineReport/FineReport%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E/
---

# 帆软报表 get_geo_json 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4Ah4XNtCTLmFiUW34lN4-AKZSUsbKnZfoxkF_V-IB-QKTMkbbdDr8lgKgV3M4jh2gqZKC8hSjmJg7fZP_cmIy6inEYhfk1C84X6ekhE-Lec9xE8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：帆软FineReport报表
- **收录日期**：2022-12-30
- **PoC 状态**：Not yet public

## 描述

FineReport v8.0版本存在任意文件读取漏洞，攻击者可利用漏洞读取网站任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adminlove520/pocWiki/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%20V8%20get_geo_json%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/banana/article/details/154470127
- https://github.com/0day404/HV-2024-POC/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%20V8%20get_geo_json%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cloud.baidu.com/article/2864929
- https://blog.csdn.net/huangyongkang666/article/details/128762993
- https://cn-sec.com/archives/3086283.html
- https://github.com/tzwlhack/Vulnerability/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%20v8.0%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%20CNVD-2018-04757.md
- https://cn-sec.com/archives/2933570.html
- https://blog.csdn.net/jj890/article/details/150407095
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/FineReport/FineReport%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E/
