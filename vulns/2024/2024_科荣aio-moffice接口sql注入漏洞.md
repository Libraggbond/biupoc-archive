---
title: 科荣AIO moffice接口SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: moffice
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NklvQc7Yj8zngrgqSdYIYsxp5jQ7UDF_nVNrU5GJosKwG8RiTfG9iTTPvFFhhJ_iN-ecRHPXE6TxlDSVHsW-msY
references:
- https://cn-sec.com/archives/2930764.html
- https://cn-sec.com/archives/2910301.html
- https://cn-sec.com/archives/2939135.html
- https://cn-sec.com/archives/2938074.html
- https://cn-sec.com/archives/3007344.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%91%E8%8D%A3AIO/%E7%A7%91%E8%8D%A3AIO-moffice%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/ibaiw/2024Hvv/blob/main/%E7%A7%91%E8%8D%A3AIO%20moffice%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/koron/keron-aio-moffice-sqli.yaml
---

# 科荣AIO moffice接口SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NklvQc7Yj8zngrgqSdYIYsxp5jQ7UDF_nVNrU5GJosKwG8RiTfG9iTTPvFFhhJ_iN-ecRHPXE6TxlDSVHsW-msY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：moffice
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

科荣AIO存在SQL注入漏洞。此漏洞是由于对planId参数缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2930764.html
- https://cn-sec.com/archives/2910301.html
- https://cn-sec.com/archives/2939135.html
- https://cn-sec.com/archives/2938074.html
- https://cn-sec.com/archives/3007344.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%91%E8%8D%A3AIO/%E7%A7%91%E8%8D%A3AIO-moffice%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/ibaiw/2024Hvv/blob/main/%E7%A7%91%E8%8D%A3AIO%20moffice%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/koron/keron-aio-moffice-sqli.yaml
