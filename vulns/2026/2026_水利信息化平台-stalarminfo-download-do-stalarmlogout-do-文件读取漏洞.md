---
title: 水利信息化平台 /stAlarmInfo/download.do;stAlarmlogout.do 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 水利信息化平台
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pADw-INA-blCxLlpt556V0OAmNEXsltXrrdYanCRZEK-E1iW_2KvDwVtseLW-aC2yDjs6fv0zthO2X49swcl_Z2-Xsae4aY3OU8L50Hqt9xK9bs1tZN9Df1oFjdknTt5N57-A37Jgw
references:
- https://github.com/zan8in/wy876-POC
- https://ddpoc.com/news.html
- http://wiki.tidesec.com/log
- https://www.cnvd.org.cn/
- https://github.com/qingchenhh/qc_poc/blob/main/%E4%B8%80%E4%BA%9B%E4%B9%B1%E4%B8%83%E5%85%AB%E7%B3%9F%E7%9A%84POC.md
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.gm7.org/archives/32778
---

# 水利信息化平台 /stAlarmInfo/download.do;stAlarmlogout.do 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pADw-INA-blCxLlpt556V0OAmNEXsltXrrdYanCRZEK-E1iW_2KvDwVtseLW-aC2yDjs6fv0zthO2X49swcl_Z2-Xsae4aY3OU8L50Hqt9xK9bs1tZN9Df1oFjdknTt5N57-A37Jgw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：水利信息化平台
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

水利信息化平台是一套面向水利行业的信息化管理平台，提供水情监测、预警管理、视频监控、设备管理等功能，广泛应用于水库管理、河道治理、防汛抗旱等水利信息化建设场景。该平台 /stAlarmInfo/download.do;stAlarmlogout.do 接口存在文件读取漏洞，攻击者可通过 fileName 参数使用路径穿越字符（../）读取服务器上的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC
- https://ddpoc.com/news.html
- http://wiki.tidesec.com/log
- https://www.cnvd.org.cn/
- https://github.com/qingchenhh/qc_poc/blob/main/%E4%B8%80%E4%BA%9B%E4%B9%B1%E4%B8%83%E5%85%AB%E7%B3%9F%E7%9A%84POC.md
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.gm7.org/archives/32778
