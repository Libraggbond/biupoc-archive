---
title: 浙江大华DVR /FileDownloadServlet Servlet 存在任意文件下载漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 大华
product: 浙江大华
published: '2023-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o7CGeBrp8psrELv_zYI_IlX4h08CFgGFj-ukcV9f4ZhGMmE35q1QjSXyVFfXw-zlK6tsAFRuJrgO2SQZS8eXSS1_iRk65B_au5FRZQZ3CBSK8ZCH3kLQ8MZOE6yQW7ktfg
references:
- https://stack.chaitin.com/vuldb/detail/1c12bfa7-9dd5-4bba-ba14-cde226ef6da0
---

# 浙江大华DVR /FileDownloadServlet Servlet 存在任意文件下载漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o7CGeBrp8psrELv_zYI_IlX4h08CFgGFj-ukcV9f4ZhGMmE35q1QjSXyVFfXw-zlK6tsAFRuJrgO2SQZS8eXSS1_iRk65B_au5FRZQZ3CBSK8ZCH3kLQ8MZOE6yQW7ktfg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：浙江大华
- **收录日期**：2023-03-21
- **PoC 状态**：Not yet public

## 描述

浙江大华DVR接入网关系统FileDownloadServlet文件filePath参数存在任意文件遍历下载漏洞，可下载系统文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/1c12bfa7-9dd5-4bba-ba14-cde226ef6da0
